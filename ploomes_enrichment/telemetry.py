"""Telemetria obrigatória em public.task_executions (Supabase claude-rotinas-log)."""

from __future__ import annotations

import time
from typing import Any

import requests

from . import config


class TelemetryRun:
    """Acumula métricas e grava uma linha em task_executions ao final.

    metrics esperadas (ver spec):
      empresas_processadas, empresas_enriquecidas, empresas_sem_dados,
      campos_preenchidos, falhas
    """

    DEFAULT_METRICS = {
        "empresas_processadas": 0,
        "empresas_enriquecidas": 0,
        "empresas_sem_dados": 0,
        "campos_preenchidos": 0,
        "falhas": 0,
    }

    def __init__(self) -> None:
        self.metrics = dict(self.DEFAULT_METRICS)
        self.artifacts: dict[str, Any] = {"deal_ids": [], "contact_ids": []}
        self.errors: list[dict] = []
        self._t0 = time.time()

    def bump(self, key: str, by: int = 1) -> None:
        self.metrics[key] = self.metrics.get(key, 0) + by

    def touched(self, deal_id: int | None = None, contact_id: int | None = None) -> None:
        if deal_id is not None:
            self.artifacts["deal_ids"].append(deal_id)
        if contact_id is not None:
            self.artifacts["contact_ids"].append(contact_id)

    def error(self, ctx: str, message: str) -> None:
        self.errors.append({"context": ctx, "message": message})

    def _status(self) -> str:
        if self.metrics["empresas_processadas"] == 0:
            return "skipped"
        if self.metrics["falhas"] and self.metrics["empresas_enriquecidas"] == 0:
            return "failed"
        if self.metrics["falhas"]:
            return "partial"
        return "success"

    def flush(self, summary: str | None = None) -> dict:
        if not (config.SUPABASE_URL and config.SUPABASE_KEY):
            return {"skipped": "SUPABASE_URL/SUPABASE_KEY ausentes"}
        duration_ms = int((time.time() - self._t0) * 1000)
        row = {
            "task_id": config.TELEMETRY_TASK_ID,
            "status": self._status(),
            "duration_ms": duration_ms,
            "metrics": self.metrics,
            "artifacts": self.artifacts,
            "errors": self.errors,
            "summary": summary or self._auto_summary(),
            "finished_at": "now()",
        }
        # finished_at via now() não é aceito no REST; deixa o banco/cliente.
        row.pop("finished_at", None)
        url = f"{config.SUPABASE_URL}/rest/v1/task_executions"
        resp = requests.post(
            url,
            headers={
                "apikey": config.SUPABASE_KEY,
                "Authorization": f"Bearer {config.SUPABASE_KEY}",
                "Content-Type": "application/json",
                "Prefer": "return=representation",
            },
            json=row,
            timeout=30,
        )
        if resp.status_code >= 400:
            return {"error": f"{resp.status_code}: {resp.text[:300]}"}
        return resp.json()

    def _auto_summary(self) -> str:
        m = self.metrics
        return (
            f"{m['empresas_enriquecidas']}/{m['empresas_processadas']} empresas "
            f"enriquecidas, {m['campos_preenchidos']} campos preenchidos, "
            f"{m['falhas']} falhas"
        )
