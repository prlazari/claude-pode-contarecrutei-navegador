"""Seleção de cases úteis a partir do CSV local da base de clientes.

Regra: somente clientes com Status != "Contrato Vencido"; escolher os 2 do
mesmo setor com NPS mais alto.
"""

from __future__ import annotations

import csv
import os
import unicodedata

from . import config


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s.strip().lower()


def _find_col(fieldnames: list[str], *candidates: str) -> str | None:
    norm_map = {_norm(f): f for f in fieldnames}
    for cand in candidates:
        if _norm(cand) in norm_map:
            return norm_map[_norm(cand)]
    # match parcial
    for cand in candidates:
        nc = _norm(cand)
        for nf, original in norm_map.items():
            if nc in nf:
                return original
    return None


def _to_float(v: str) -> float:
    if not v:
        return float("-inf")
    v = v.strip().replace(",", ".")
    try:
        return float(v)
    except ValueError:
        return float("-inf")


def pick_cases(setor: str, csv_path: str | None = None, n: int | None = None) -> list[dict]:
    """Retorna até ``n`` cases do mesmo setor, ordenados por NPS desc."""
    path = csv_path or config.CASES_CSV_PATH
    n = n or config.CASES_COUNT
    if not os.path.exists(path):
        return []

    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        if not rows:
            return []
        fields = reader.fieldnames or []

    col_setor = _find_col(fields, "setor", "segmento", "industria", "indústria")
    col_status = _find_col(fields, "status")
    col_nps = _find_col(fields, "nps", "nps medio", "nps médio")
    col_nome = _find_col(fields, "cliente", "nome", "empresa", "razao social")

    target = _norm(setor)
    candidates = []
    for r in rows:
        if col_status and _norm(r.get(col_status, "")) == _norm(config.CASES_EXCLUDE_STATUS):
            continue
        if col_setor and target and target not in _norm(r.get(col_setor, "")):
            continue
        candidates.append(r)

    candidates.sort(key=lambda r: _to_float(r.get(col_nps, "")) if col_nps else 0, reverse=True)

    out = []
    for r in candidates[:n]:
        out.append(
            {
                "nome": r.get(col_nome, "") if col_nome else "",
                "setor": r.get(col_setor, "") if col_setor else "",
                "nps": r.get(col_nps, "") if col_nps else "",
            }
        )
    return out


def format_cases(cases: list[dict]) -> str:
    """Texto curto para o campo 'Cases Úteis'."""
    parts = []
    for c in cases:
        nome = c.get("nome", "").strip()
        if not nome:
            continue
        nps = c.get("nps", "").strip()
        parts.append(f"{nome} (NPS {nps})" if nps else nome)
    return "; ".join(parts)
