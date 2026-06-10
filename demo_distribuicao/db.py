"""Operações Supabase para demo_atribuicoes e task_executions."""

from __future__ import annotations

import time
from datetime import datetime, timezone
from typing import Any

import requests

from . import config


def _headers() -> dict:
    return {
        "apikey": config.SUPABASE_KEY,
        "Authorization": f"Bearer {config.SUPABASE_KEY}",
        "Content-Type": "application/json",
        "Prefer": "return=representation",
    }


def _base(path: str) -> str:
    return f"{config.SUPABASE_URL}/rest/v1/{path}"


# ---------------------------------------------------------------------------
# Leitura
# ---------------------------------------------------------------------------

def get_assigned_event_ids() -> set[str]:
    """Retorna todos os event_ids já registrados em demo_atribuicoes."""
    resp = requests.get(
        _base("demo_atribuicoes"),
        headers=_headers(),
        params={"select": "event_id"},
        timeout=15,
    )
    resp.raise_for_status()
    return {row["event_id"] for row in resp.json()}


def get_week_load() -> dict[str, int]:
    """Retorna demos futuros por closer (event_start >= now)."""
    now_iso = datetime.now(timezone.utc).isoformat()
    resp = requests.get(
        _base("demo_atribuicoes"),
        headers=_headers(),
        params={
            "select": "closer",
            "event_start": f"gte.{now_iso}",
        },
        timeout=15,
    )
    resp.raise_for_status()
    load: dict[str, int] = {c["name"]: 0 for c in config.ACTIVE_CLOSERS}
    for row in resp.json():
        name = row["closer"]
        load[name] = load.get(name, 0) + 1
    return load


def get_pending_notifications() -> list[dict]:
    """Retorna atribuições futuras ainda não notificadas."""
    now_iso = datetime.now(timezone.utc).isoformat()
    resp = requests.get(
        _base("demo_atribuicoes"),
        headers=_headers(),
        params={
            "select": "*",
            "notificado": "eq.false",
            "event_start": f"gte.{now_iso}",
            "order": "event_start.asc",
        },
        timeout=15,
    )
    resp.raise_for_status()
    return resp.json()


# ---------------------------------------------------------------------------
# Escrita
# ---------------------------------------------------------------------------

def insert_assignment(row: dict) -> dict:
    """Insere uma nova atribuição; retorna o registro criado."""
    resp = requests.post(
        _base("demo_atribuicoes"),
        headers=_headers(),
        json=row,
        timeout=15,
    )
    resp.raise_for_status()
    return resp.json()[0] if resp.json() else {}


def mark_notified(row_id: int, method: str) -> None:
    """Atualiza notificado=true e appenda método no criterio."""
    # Primeiro busca o criterio atual para append não destrutivo
    resp = requests.get(
        _base("demo_atribuicoes"),
        headers=_headers(),
        params={"select": "criterio", "id": f"eq.{row_id}"},
        timeout=15,
    )
    resp.raise_for_status()
    rows = resp.json()
    old_criterio = rows[0]["criterio"] if rows else ""
    now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    new_criterio = f"{old_criterio}; NOTIFICADO via {method} em {now_str}"

    patch = requests.patch(
        _base("demo_atribuicoes"),
        headers=_headers(),
        params={"id": f"eq.{row_id}"},
        json={"notificado": True, "criterio": new_criterio},
        timeout=15,
    )
    patch.raise_for_status()


# ---------------------------------------------------------------------------
# Telemetria
# ---------------------------------------------------------------------------

def log_run(
    status: str,
    summary: dict[str, Any],
    errors: list[dict],
    duration_ms: int,
) -> dict:
    """Grava execução em public.task_executions."""
    if not (config.SUPABASE_URL and config.SUPABASE_KEY):
        return {"skipped": "credenciais ausentes"}
    row = {
        "task_id": config.TASK_ID,
        "status": status,
        "duration_ms": duration_ms,
        "metrics": {
            "demos_encontradas": summary.get("demos_encontradas", 0),
            "novas_atribuicoes": summary.get("novas_atribuicoes", 0),
            "notificados_whatsapp": summary.get("notificados_whatsapp", 0),
            "notificados_slack": summary.get("notificados_slack", 0),
            "falhas": len(errors),
        },
        "artifacts": summary.get("artifacts", {}),
        "errors": errors,
        "summary": summary,
    }
    resp = requests.post(
        _base("task_executions"),
        headers=_headers(),
        json=row,
        timeout=15,
    )
    if resp.status_code >= 400:
        return {"error": f"{resp.status_code}: {resp.text[:300]}"}
    result = resp.json()
    return result[0] if isinstance(result, list) else result
