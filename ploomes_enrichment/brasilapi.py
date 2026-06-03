"""Consulta de CNPJ na BrasilAPI."""

from __future__ import annotations

import re

import requests

BRASILAPI_CNPJ = "https://brasilapi.com.br/api/cnpj/v1/{cnpj}"


def normalize_cnpj(raw: str) -> str | None:
    """Mantém só dígitos; retorna None se não tiver 14 dígitos."""
    if not raw:
        return None
    digits = re.sub(r"\D", "", raw)
    return digits if len(digits) == 14 else None


def lookup(cnpj: str) -> dict | None:
    """Retorna {cnpj, razao_social, nome_real, cnae, cnae_descricao} ou None."""
    norm = normalize_cnpj(cnpj)
    if not norm:
        return None
    resp = requests.get(BRASILAPI_CNPJ.format(cnpj=norm), timeout=30)
    if resp.status_code != 200:
        return None
    d = resp.json()
    return {
        "cnpj": norm,
        "razao_social": d.get("razao_social"),
        # nome fantasia quando houver, senão razão social
        "nome_real": d.get("nome_fantasia") or d.get("razao_social"),
        "cnae": d.get("cnae_fiscal"),
        "cnae_descricao": d.get("cnae_fiscal_descricao"),
        "uf": d.get("uf"),
        "municipio": d.get("municipio"),
    }
