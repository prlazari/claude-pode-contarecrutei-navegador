"""Cliente HTTP fino para a Public API 2 do Ploomes.

Cuida das três regras críticas de OtherProperties:

1. Nunca sobrescrever campo já preenchido.
2. Sempre reenviar as OtherProperties existentes no PATCH (senão apaga tudo).
3. ``$expand=OtherProperties`` pode devolver 403 — há fallback sem expand.
"""

from __future__ import annotations

from typing import Any

import requests

from . import config


class PloomesError(RuntimeError):
    pass


def _headers() -> dict[str, str]:
    if not config.PLOOMES_API_KEY:
        raise PloomesError(
            "PLOOMES_API_KEY não definida. Exporte a variável de ambiente "
            "antes de rodar a rotina."
        )
    return {
        "User-Key": config.PLOOMES_API_KEY,
        "Content-Type": "application/json",
    }


def _request(method: str, path: str, **kwargs: Any) -> dict:
    url = f"{config.PLOOMES_BASE_URL}{path}"
    resp = requests.request(method, url, headers=_headers(), timeout=60, **kwargs)
    if resp.status_code >= 400:
        raise PloomesError(f"{method} {path} -> {resp.status_code}: {resp.text[:500]}")
    if resp.text.strip():
        return resp.json()
    return {}


# --- Leitura ----------------------------------------------------------------

def get_deals(filter_expr: str, top: int = 300) -> list[dict]:
    """Lista deals por filtro OData, expandindo o contato e suas tags."""
    params = {
        "$filter": filter_expr,
        "$top": str(top),
        "$expand": "Tags",
        "$select": "Id,Title,ContactId,StageId,StatusId,PipelineId,OwnerId",
    }
    return _request("GET", "/Deals", params=params).get("value", [])


def get_contact(contact_id: int) -> dict:
    """Busca um contato com OtherProperties; faz fallback se o expand der 403."""
    try:
        data = _request(
            "GET",
            f"/Contacts({contact_id})",
            params={"$expand": "OtherProperties"},
        )
    except PloomesError as exc:
        if "403" not in str(exc):
            raise
        # Fallback: sem expand. OtherProperties virá vazio/ausente.
        data = _request("GET", f"/Contacts({contact_id})")
    value = data.get("value", data)
    if isinstance(value, list):
        if not value:
            raise PloomesError(f"Contato {contact_id} não encontrado.")
        return value[0]
    return value


# --- OtherProperties: parsing e merge ---------------------------------------

_VALUE_KEYS = (
    "StringValue",
    "BigStringValue",
    "DecimalValue",
    "IntegerValue",
    "DateTimeValue",
    "BoolValue",
    "ObjectValueName",
)


def _field_key_for(logical: str, props: list[dict]) -> str | None:
    """Encontra o FieldKey real casando pelo prefixo configurado."""
    prefix = config.CONTACT_FIELD_PREFIXES[logical]
    for p in props:
        fk = p.get("FieldKey", "")
        if fk.startswith(prefix):
            return fk
    return None


def prop_value(prop: dict) -> Any:
    for k in _VALUE_KEYS:
        v = prop.get(k)
        if v not in (None, "", []):
            return v
    return None


def is_field_filled(logical: str, props: list[dict]) -> bool:
    prefix = config.CONTACT_FIELD_PREFIXES[logical]
    for p in props:
        if p.get("FieldKey", "").startswith(prefix):
            return prop_value(p) is not None
    return False


def filled_status(contact: dict) -> dict[str, bool]:
    """Mapa {campo_lógico: já_preenchido?} para todos os campos gerenciados."""
    props = contact.get("OtherProperties") or []
    status = {f: is_field_filled(f, props) for f in config.CONTACT_FIELD_PREFIXES}
    for logical, native in config.CONTACT_NATIVE_FIELDS.items():
        status[logical] = bool(contact.get(native))
    return status


def build_contact_patch(contact: dict, updates: dict[str, Any]) -> dict:
    """Monta o corpo do PATCH preservando dados já salvos.

    ``updates`` usa chaves lógicas (ver config). Campos nativos viram chaves
    nativas; campos de OtherProperties são mesclados na lista existente sem
    sobrescrever valores já preenchidos.
    """
    existing_props = [dict(p) for p in (contact.get("OtherProperties") or [])]
    body: dict[str, Any] = {}

    # Campos nativos.
    for logical, native in config.CONTACT_NATIVE_FIELDS.items():
        if logical in updates and updates[logical] not in (None, ""):
            if not contact.get(native):  # nunca sobrescreve
                body[native] = updates[logical]

    # OtherProperties: começa com TODAS as existentes (regra 2).
    by_key: dict[str, dict] = {p["FieldKey"]: p for p in existing_props}

    for logical, value in updates.items():
        if logical not in config.CONTACT_FIELD_PREFIXES:
            continue
        if value in (None, ""):
            continue
        if is_field_filled(logical, existing_props):  # regra 1
            continue
        fk = _field_key_for(logical, existing_props)
        if fk is None:
            # Campo ainda não existe na lista — usa o prefixo como chave base.
            # Para que o Ploomes aceite é preciso o GUID completo; quando o
            # expand devolveu a lista, fk já terá sido encontrado acima.
            # Sem GUID completo não há como criar; registra para o chamador.
            body.setdefault("_unresolved_fields", []).append(logical)
            continue
        # Aplica truncamento de texto, se houver.
        if logical in config.TEXT_FIELD_MAX_CHARS and isinstance(value, str):
            value = value[: config.TEXT_FIELD_MAX_CHARS[logical]]
        entry = {"FieldKey": fk}
        if logical in config.CONTACT_DECIMAL_FIELDS:
            entry["DecimalValue"] = float(value)
        else:
            entry["StringValue"] = str(value)
        by_key[fk] = entry

    props = list(by_key.values())
    if props:
        body["OtherProperties"] = props
    return body


# --- Escrita ----------------------------------------------------------------

def patch_contact(contact_id: int, body: dict) -> dict:
    body = {k: v for k, v in body.items() if not k.startswith("_")}
    if not body:
        return {}
    return _request("PATCH", f"/Contacts({contact_id})", json=body)


def patch_deal(deal_id: int, body: dict) -> dict:
    if not body:
        return {}
    return _request("PATCH", f"/Deals({deal_id})", json=body)


def build_deal_patch(deal: dict, vagas_mes: float | None) -> dict:
    """Renomeia título 'Empresa de X' e aplica a tag de faixa de vagas/mês."""
    body: dict[str, Any] = {}
    title = deal.get("Title") or ""
    if title.strip().lower().startswith("empresa de "):
        # Marca para o chamador definir o novo título (nome real da empresa).
        body["_rename_title"] = True

    if vagas_mes is not None:
        tag = config.vagas_mes_tag(vagas_mes)
        if tag is not None:
            existing = [t.get("TagId") for t in (deal.get("Tags") or [])]
            if tag not in existing:
                tag_ids = [t for t in existing if t is not None] + [tag]
                body["Tags"] = [{"TagId": t} for t in tag_ids]
    return body
