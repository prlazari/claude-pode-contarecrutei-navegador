"""Lógica de atribuição de demos a closers.

Prioridade:
  1. calendar_attendee  — um closer já está no convite do evento
  2. balanceamento_carga — closer com menos demos futuras no período
"""

from __future__ import annotations

import re
from typing import Any

from . import config


_CLOSER_EMAILS = {c["email"] for c in config.ACTIVE_CLOSERS}


def _parse_lead_info(event: dict) -> dict:
    """Extrai nome, email e telefone do lead a partir da descrição HTML do evento."""
    desc = event.get("description", "") or ""
    # Remove tags HTML
    text = re.sub(r"<[^>]+>", " ", desc)
    text = re.sub(r"&[a-z]+;", " ", text)

    phone_match = re.search(r"\b(\d[\d\s\-\(\)]{7,16}\d)\b", text)
    email_match = re.search(r"[\w.\-+]+@[\w.\-]+\.[a-z]{2,}", text)
    # Nome: primeira linha não-vazia após "Reservado por"
    nome_match = re.search(r"Reservado por\s+(.+?)(?:\n|$)", text, re.IGNORECASE)

    return {
        "lead_nome": nome_match.group(1).strip() if nome_match else "",
        "lead_email": email_match.group(0) if email_match else "",
        "lead_telefone": phone_match.group(1).strip() if phone_match else "",
    }


def _extract_empresa(event: dict) -> str:
    """Tenta extrair o nome da empresa da descrição do evento."""
    desc = event.get("description", "") or ""
    text = re.sub(r"<[^>]+>", " ", desc)
    m = re.search(
        r"(?:nome da sua empresa|site da sua empresa|Confirme o site)[^\n]*\n\s*(.+?)(?:\n|$)",
        text,
        re.IGNORECASE,
    )
    if m:
        candidate = m.group(1).strip()
        # Ignora URLs longas como empresa
        if len(candidate) < 80 and "http" not in candidate.lower():
            return candidate
    summary = event.get("summary", "")
    m2 = re.search(r"\+\s*(.+?)(?:\s*\(|$)", summary)
    return m2.group(1).strip() if m2 else ""


def _find_calendar_closer(event: dict) -> dict | None:
    """Retorna o closer cujo email está nos attendees do evento."""
    for att in event.get("attendees", []):
        email = att.get("email", "")
        if email in _CLOSER_EMAILS:
            closer = config.CLOSER_BY_EMAIL.get(email)
            if closer and closer["active"]:
                return closer
    return None


def assign_event(event: dict, week_load: dict[str, int]) -> dict:
    """Decide qual closer recebe o evento e retorna o registro para inserção.

    Retorna um dict pronto para inserir em demo_atribuicoes.
    """
    closer = _find_calendar_closer(event)
    if closer:
        criterio = f"calendar_attendee; {closer['email']} consta no convite"
    else:
        # Balanceamento de carga: menor número de demos futuras
        sorted_closers = sorted(
            config.ACTIVE_CLOSERS,
            key=lambda c: (week_load.get(c["name"], 0), c["name"]),
        )
        closer = sorted_closers[0]
        load_str = "; ".join(
            f"{c['name']}={week_load.get(c['name'], 0)}" for c in config.ACTIVE_CLOSERS
        )
        criterio = f"balanceamento_carga; {closer['name']} menor carga ({load_str})"

    lead = _parse_lead_info(event)
    empresa = _extract_empresa(event)

    # Atualiza carga em memória para evitar duplicação no mesmo run
    week_load[closer["name"]] = week_load.get(closer["name"], 0) + 1

    start_dt = (
        event.get("start", {}).get("dateTime")
        or event.get("start", {}).get("date")
        or ""
    )

    extra_info = []
    if lead["lead_nome"]:
        extra_info.append(lead["lead_nome"])
    if lead["lead_email"]:
        extra_info.append(lead["lead_email"])
    if lead["lead_telefone"]:
        extra_info.append(lead["lead_telefone"])
    if empresa:
        extra_info.append(f"site: {empresa}")

    if extra_info:
        criterio += "; " + "; ".join(extra_info)

    return {
        "event_id": event["id"],
        "event_summary": event.get("summary", ""),
        "event_start": start_dt,
        "empresa": empresa or None,
        "closer": closer["name"],
        "closer_email": closer["email"],
        "criterio": criterio,
        "notificado": False,
        "site": None,
        "linkedin_url": None,
    }


def build_assignments(
    events: list[dict],
    already_assigned: set[str],
    week_load: dict[str, int],
) -> list[dict]:
    """Filtra eventos novos e retorna lista de atribuições prontas para inserção."""
    results = []
    for ev in events:
        if ev["id"] in already_assigned:
            continue
        # Ignora eventos cancelados
        if ev.get("status") == "cancelled":
            continue
        row = assign_event(ev, week_load)
        results.append(row)
    return results
