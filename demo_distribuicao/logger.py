"""Gravação de execuções em task_executions no Supabase."""
import json
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone
from typing import Optional

from .config import SUPABASE_KEY, SUPABASE_URL, TASK_ID


def log_execution(
    status: str,
    summary: str,
    metrics: dict,
    artifacts: Optional[dict] = None,
    errors: Optional[list] = None,
    started_at: Optional[datetime] = None,
    duration_ms: Optional[int] = None,
) -> dict:
    """Insere uma linha em public.task_executions. Retorna {"success": bool}."""
    if not SUPABASE_KEY:
        return {"success": False, "error": "SUPABASE_KEY não configurada"}

    now = datetime.now(timezone.utc)
    started = started_at or now
    dur = duration_ms if duration_ms is not None else 0

    row = {
        "task_id": TASK_ID,
        "started_at": started.isoformat(),
        "finished_at": now.isoformat(),
        "status": status,
        "duration_ms": dur,
        "metrics": metrics,
        "artifacts": artifacts or {},
        "errors": errors or [],
        "summary": summary,
    }

    url = f"{SUPABASE_URL}/rest/v1/task_executions"
    data = json.dumps(row).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "Prefer": "return=representation",
    }

    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            body = resp.read().decode("utf-8")
            return {"success": True, "row": json.loads(body)}
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        return {"success": False, "error": f"HTTP {exc.code}: {body[:300]}"}
    except Exception as exc:
        return {"success": False, "error": str(exc)}
