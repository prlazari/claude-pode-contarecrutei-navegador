"""Notificação de atribuições: tenta WhatsApp (SSH→Evolution API) antes de Slack."""

from __future__ import annotations

import json
import re
import subprocess
from datetime import datetime, timezone
from typing import Any

import requests

from . import config


# ---------------------------------------------------------------------------
# Formatação da mensagem
# ---------------------------------------------------------------------------

def _fmt_dt(iso_str: str) -> str:
    """Converte ISO timestamp para 'DD/MM às HH:MM BRT'."""
    try:
        dt = datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
        # Converte para BRT (UTC-3)
        from datetime import timedelta
        brt = dt.astimezone(timezone(timedelta(hours=-3)))
        return brt.strftime("%d/%m às %H:%M BRT")
    except Exception:
        return iso_str


def build_whatsapp_message(row: dict) -> str:
    summary = row.get("event_summary", "")
    empresa = row.get("empresa") or "—"
    event_start = _fmt_dt(row.get("event_start", ""))
    criterio = row.get("criterio", "")
    closer = row.get("closer", "")

    lines = [
        f"🎯 *Nova DEMO atribuída — {closer}*",
        "",
        f"*Evento:* {summary}",
        f"*Empresa:* {empresa}",
        f"*Horário:* {event_start}",
        "",
        f"_Critério: {criterio[:120]}{'…' if len(criterio) > 120 else ''}_",
    ]
    return "\n".join(lines)


def build_slack_message(row: dict) -> str:
    summary = row.get("event_summary", "")
    empresa = row.get("empresa") or "—"
    event_start = _fmt_dt(row.get("event_start", ""))
    criterio = row.get("criterio", "")

    lines = [
        f"🎯 *Nova DEMO atribuída para você*",
        "",
        f"*Evento:* {summary}",
        f"*Empresa:* {empresa}",
        f"*Horário:* {event_start}",
        "",
        f"_Critério: {criterio[:200]}{'…' if len(criterio) > 200 else ''}_",
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# WhatsApp via Evolution API (SSH ou HTTPS direto)
# ---------------------------------------------------------------------------

def _clean_phone(phone: str) -> str:
    digits = re.sub(r"\D", "", phone)
    if not digits.startswith("55"):
        digits = "55" + digits
    return digits


def _send_evolution_direct(phone: str, message: str) -> dict:
    """Chama Evolution API via HTTPS direto (sem SSH)."""
    url = f"{config.EVOLUTION_API_URL.rstrip('/')}/message/sendText/{config.EVOLUTION_INSTANCE}"
    payload = {"number": _clean_phone(phone), "text": message}
    resp = requests.post(
        url,
        headers={
            "Content-Type": "application/json",
            "apikey": config.EVOLUTION_API_KEY,
        },
        json=payload,
        timeout=20,
    )
    resp.raise_for_status()
    return resp.json()


def _send_evolution_ssh(phone: str, message: str) -> dict:
    """SSH no VPS e chama Evolution API local via curl."""
    if not config.VPS_HOST:
        raise ValueError("VPS_HOST não configurado")

    payload_json = json.dumps(
        {"number": _clean_phone(phone), "text": message}
    ).replace("'", "'\\''")

    api_url = (config.EVOLUTION_API_URL or "http://localhost:8080").rstrip("/")
    curl_cmd = (
        f"curl -s -w '\\n%{{http_code}}' -X POST "
        f"'{api_url}/message/sendText/{config.EVOLUTION_INSTANCE}' "
        f"-H 'Content-Type: application/json' "
        f"-H 'apikey: {config.EVOLUTION_API_KEY}' "
        f"-d '{payload_json}'"
    )

    ssh_cmd = ["ssh", "-o", "StrictHostKeyChecking=no", "-o", "BatchMode=yes",
               "-o", "ConnectTimeout=10"]
    if config.VPS_SSH_KEY:
        ssh_cmd += ["-i", config.VPS_SSH_KEY]
    ssh_cmd += [f"{config.VPS_USER}@{config.VPS_HOST}", curl_cmd]

    result = subprocess.run(ssh_cmd, capture_output=True, text=True, timeout=30)
    if result.returncode != 0:
        raise RuntimeError(f"SSH falhou ({result.returncode}): {result.stderr[:200]}")

    lines = result.stdout.strip().split("\n")
    http_code = int(lines[-1]) if lines[-1].isdigit() else 0
    body = "\n".join(lines[:-1])
    if http_code >= 400:
        raise RuntimeError(f"Evolution API HTTP {http_code}: {body[:200]}")
    return json.loads(body) if body else {}


def send_whatsapp(phone: str, message: str) -> tuple[bool, str]:
    """Tenta enviar WhatsApp. Retorna (sucesso, método_ou_erro)."""
    if not phone:
        return False, "telefone não configurado"
    if not config.EVOLUTION_API_KEY or not config.EVOLUTION_INSTANCE:
        return False, "EVOLUTION_API_KEY / EVOLUTION_INSTANCE não configurados"

    # Modo direto HTTPS tem precedência se EVOLUTION_API_URL é público
    if config.EVOLUTION_API_URL and not config.VPS_HOST:
        try:
            _send_evolution_direct(phone, message)
            return True, "Evolution API HTTPS"
        except Exception as e:
            return False, f"Evolution HTTPS falhou: {e}"

    # Modo SSH
    if config.VPS_HOST:
        try:
            _send_evolution_ssh(phone, message)
            return True, "Evolution API SSH"
        except Exception as e:
            return False, f"Evolution SSH falhou: {e}"

    return False, "nenhuma rota Evolution configurada"


# ---------------------------------------------------------------------------
# Slack fallback (via API HTTP direta com bot token)
# ---------------------------------------------------------------------------

def send_slack_dm(slack_id: str, message: str) -> tuple[bool, str]:
    """Envia DM via Slack Web API com SLACK_BOT_TOKEN."""
    if not config.SLACK_BOT_TOKEN:
        return False, "SLACK_BOT_TOKEN não configurado"
    resp = requests.post(
        "https://slack.com/api/chat.postMessage",
        headers={"Authorization": f"Bearer {config.SLACK_BOT_TOKEN}"},
        json={"channel": slack_id, "text": message},
        timeout=15,
    )
    data = resp.json()
    if not data.get("ok"):
        return False, f"Slack erro: {data.get('error', 'unknown')}"
    return True, "Slack DM"


# ---------------------------------------------------------------------------
# Notificador principal
# ---------------------------------------------------------------------------

def notify(row: dict) -> dict[str, Any]:
    """Envia notificação para o closer da atribuição.

    Tenta em ordem: WhatsApp SSH/HTTPS → Slack DM.
    Retorna {'success': bool, 'method': str, 'error': str|None}.
    """
    closer_cfg = config.CLOSER_BY_NAME.get(row.get("closer", ""))
    if not closer_cfg:
        return {"success": False, "method": None, "error": "closer não encontrado no roster"}

    # 1. WhatsApp
    phone = closer_cfg.get("whatsapp", "")
    wapp_msg = build_whatsapp_message(row)
    ok, method = send_whatsapp(phone, wapp_msg)
    if ok:
        return {"success": True, "method": method, "error": None}

    wapp_error = method  # armazena motivo da falha

    # 2. Slack DM fallback
    slack_id = closer_cfg.get("slack_id", "")
    slack_msg = build_slack_message(row)
    ok2, method2 = send_slack_dm(slack_id, slack_msg)
    if ok2:
        return {"success": True, "method": f"Slack DM (WhatsApp indisponível: {wapp_error})", "error": None}

    return {
        "success": False,
        "method": None,
        "error": f"WhatsApp: {wapp_error} | Slack: {method2}",
    }
