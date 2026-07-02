"""Acesso REST (PostgREST) à tabela public.demo_atribuicoes.

Toda escrita passa por `get_existing_assignment` primeiro — é isso que
garante idempotência (um evento nunca ganha um segundo closer conflitante
só porque a rotina rodou de novo na mesma hora).
"""

from __future__ import annotations

from typing import Any

import requests

from . import config


def _headers() -> dict:
    if not (config.SUPABASE_URL and config.SUPABASE_KEY):
        raise RuntimeError("SUPABASE_URL/SUPABASE_KEY ausentes")
    return {
        "apikey": config.SUPABASE_KEY,
        "Authorization": f"Bearer {config.SUPABASE_KEY}",
        "Content-Type": "application/json",
    }


def get_existing_assignment(event_id: str) -> dict | None:
    """Última atribuição (por atribuido_em) para este event_id, se houver."""
    url = f"{config.SUPABASE_URL}/rest/v1/demo_atribuicoes"
    resp = requests.get(
        url,
        headers=_headers(),
        params={
            "event_id": f"eq.{event_id}",
            "order": "atribuido_em.desc",
            "limit": 1,
        },
        timeout=30,
    )
    resp.raise_for_status()
    rows = resp.json()
    return rows[0] if rows else None


def load_by_closer(window_days: int) -> dict[str, int]:
    """Conta demos por closer nos últimos `window_days`, contando cada
    event_id uma única vez (usa a atribuição mais recente por evento) para
    não deixar duplicatas históricas inflarem a carga de um closer."""
    from datetime import datetime, timedelta, timezone

    cutoff = (datetime.now(timezone.utc) - timedelta(days=window_days)).strftime(
        "%Y-%m-%dT%H:%M:%SZ"
    )
    url = f"{config.SUPABASE_URL}/rest/v1/demo_atribuicoes"
    resp = requests.get(
        url,
        headers=_headers(),
        params={
            "select": "event_id,closer,atribuido_em",
            "atribuido_em": f"gte.{cutoff}",
            "order": "atribuido_em.desc",
            "limit": 2000,
        },
        timeout=30,
    )
    resp.raise_for_status()
    rows = [r for r in resp.json() if r.get("event_id")]
    latest_per_event: dict[str, dict] = {}
    for row in rows:
        eid = row["event_id"]
        if eid not in latest_per_event:
            latest_per_event[eid] = row
    counts = {name: 0 for name in config.CLOSERS}
    for row in latest_per_event.values():
        closer = row.get("closer")
        if closer in counts:
            counts[closer] += 1
    return counts


def insert_assignment(row: dict[str, Any]) -> dict:
    url = f"{config.SUPABASE_URL}/rest/v1/demo_atribuicoes"
    resp = requests.post(
        url,
        headers={**_headers(), "Prefer": "return=representation"},
        json=row,
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()[0]


def mark_notified(row_id: int) -> dict:
    url = f"{config.SUPABASE_URL}/rest/v1/demo_atribuicoes"
    resp = requests.patch(
        url,
        headers={**_headers(), "Prefer": "return=representation"},
        params={"id": f"eq.{row_id}"},
        json={"notificado": True},
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()[0]
