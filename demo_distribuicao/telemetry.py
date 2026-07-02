"""Telemetria obrigatória em public.task_executions (Supabase claude-rotinas-log)."""

from __future__ import annotations

import time
from typing import Any

import requests

from . import config


class TelemetryRun:
    DEFAULT_METRICS = {
        "eventos_calendario": 0,
        "demos_novas": 0,
        "demos_ja_atribuidas": 0,
        "notificacoes_enviadas": 0,
        "falhas": 0,
    }

    def __init__(self) -> None:
        self.metrics = dict(self.DEFAULT_METRICS)
        self.artifacts: dict[str, Any] = {"event_ids": []}
        self.errors: list[dict] = []
        self._t0 = time.time()

    def bump(self, key: str, by: int = 1) -> None:
        self.metrics[key] = self.metrics.get(key, 0) + by

    def touched(self, event_id: str) -> None:
        self.artifacts["event_ids"].append(event_id)

    def error(self, tipo: str, detalhe: str) -> None:
        self.errors.append({"tipo": tipo, "detalhe": detalhe})

    def _status(self) -> str:
        if self.metrics["eventos_calendario"] == 0:
            return "skipped"
        if self.metrics["demos_novas"] == 0:
            return "skipped"
        if self.metrics["falhas"] and self.metrics["notificacoes_enviadas"] == 0:
            return "partial"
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
        }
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
            f"{m['demos_novas']} demos novas distribuídas, "
            f"{m['demos_ja_atribuidas']} já atribuídas, "
            f"{m['notificacoes_enviadas']} notificações enviadas, "
            f"{m['falhas']} falhas"
        )
