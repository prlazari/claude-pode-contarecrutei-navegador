"""Envio de WhatsApp via Evolution API.

Histórico (ver public.task_executions, task_id=demo-distribuicao-closers):
este canal nunca funcionou nos ambientes de execução da rotina — sem acesso
SSH, sem EVOLUTION_API_KEY/EVOLUTION_API_URL, DNS do VPS não resolve. Quando
as credenciais não estão configuradas, retorna um erro estruturado em vez de
tentar a chamada; o SKILL.md instrui o fallback para Slack (DM ao closer +
resumo em #resumo-demos) nesse caso.
"""

from __future__ import annotations

import requests

from . import config


def send_whatsapp(phone: str, message: str) -> dict:
    if not (config.EVOLUTION_API_URL and config.EVOLUTION_API_KEY and config.EVOLUTION_INSTANCE):
        return {
            "ok": False,
            "error": "EVOLUTION_API_URL/EVOLUTION_API_KEY/EVOLUTION_INSTANCE ausentes neste ambiente",
        }
    if not phone:
        return {"ok": False, "error": "telefone do closer não configurado"}
    url = f"{config.EVOLUTION_API_URL}/message/sendText/{config.EVOLUTION_INSTANCE}"
    try:
        resp = requests.post(
            url,
            headers={"apikey": config.EVOLUTION_API_KEY, "Content-Type": "application/json"},
            json={"number": phone, "text": message},
            timeout=20,
        )
    except requests.RequestException as exc:
        return {"ok": False, "error": f"falha de rede: {exc}"}
    if resp.status_code >= 400:
        return {"ok": False, "error": f"{resp.status_code}: {resp.text[:300]}"}
    return {"ok": True, "response": resp.json()}
