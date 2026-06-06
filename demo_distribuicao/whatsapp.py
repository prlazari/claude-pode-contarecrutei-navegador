"""Envio de mensagens WhatsApp via Evolution API sobre SSH."""
import json
import os
import re
import subprocess
from typing import Optional

from .config import (
    EVOLUTION_API_KEY,
    EVOLUTION_API_PORT,
    EVOLUTION_INSTANCE,
    EVOLUTION_VPS_HOST,
    EVOLUTION_VPS_KEY_PATH,
    EVOLUTION_VPS_PORT,
    EVOLUTION_VPS_USER,
)


def _sanitize_phone(phone: str) -> str:
    """Remove formatação e garante prefixo 55 (Brasil)."""
    digits = re.sub(r"\D", "", phone)
    if not digits:
        return ""
    if not digits.startswith("55"):
        digits = "55" + digits
    return digits


def send_message(phone: str, message: str) -> dict:
    """Envia mensagem pelo Evolution API via SSH. Retorna {"success": bool, ...}."""
    if not all([EVOLUTION_VPS_HOST, EVOLUTION_API_KEY, EVOLUTION_INSTANCE]):
        return {
            "success": False,
            "error": "Evolution API não configurada (EVOLUTION_VPS_HOST / EVOLUTION_API_KEY / EVOLUTION_INSTANCE ausentes)",
        }

    clean_phone = _sanitize_phone(phone)
    if len(clean_phone) < 12:
        return {"success": False, "error": f"Telefone inválido: '{phone}'"}

    payload = json.dumps(
        {"number": clean_phone, "textMessage": {"text": message}},
        ensure_ascii=False,
    )
    # Escapa aspas simples no payload para não quebrar o shell remoto
    payload_escaped = payload.replace("'", "'\"'\"'")

    curl_cmd = (
        f"curl -sf -X POST "
        f"http://localhost:{EVOLUTION_API_PORT}/message/sendText/{EVOLUTION_INSTANCE} "
        f"-H 'apikey: {EVOLUTION_API_KEY}' "
        f"-H 'Content-Type: application/json' "
        f"-d '{payload_escaped}'"
    )

    ssh_cmd = [
        "ssh",
        "-i", os.path.expanduser(EVOLUTION_VPS_KEY_PATH),
        "-p", EVOLUTION_VPS_PORT,
        "-o", "StrictHostKeyChecking=no",
        "-o", "ConnectTimeout=10",
        "-o", "BatchMode=yes",
        f"{EVOLUTION_VPS_USER}@{EVOLUTION_VPS_HOST}",
        curl_cmd,
    ]

    try:
        result = subprocess.run(ssh_cmd, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            return {"success": True, "phone": clean_phone, "response": result.stdout[:500]}
        return {
            "success": False,
            "error": (result.stderr or f"ssh exited {result.returncode}").strip()[:500],
        }
    except subprocess.TimeoutExpired:
        return {"success": False, "error": "Timeout na conexão SSH (30s)"}
    except FileNotFoundError:
        return {"success": False, "error": "ssh não encontrado no PATH"}
    except Exception as exc:
        return {"success": False, "error": str(exc)}


def format_closer_message(
    closer: str,
    empresa: str,
    event_start_brt: str,
    lead_phone: str = "",
    lead_email: str = "",
    qualificacao: str = "",
    vagas_mes: str = "",
    meet_link: str = "",
) -> str:
    """Formata mensagem WhatsApp para o closer com detalhes da demo."""
    lines = [
        f"🎯 *Demo atribuída – {empresa}*",
        "",
        f"Olá, {closer}! Uma nova demo foi adicionada ao seu calendário:",
        "",
        f"📅 *Horário (BRT):* {event_start_brt}",
        f"🏢 *Empresa:* {empresa}",
    ]
    if vagas_mes:
        lines.append(f"📊 *Vagas/mês:* {vagas_mes}")
    if lead_phone:
        lines.append(f"📱 *Tel do lead:* {lead_phone}")
    if lead_email:
        lines.append(f"📧 *E-mail do lead:* {lead_email}")
    if meet_link:
        lines.append(f"🔗 *Meet:* {meet_link}")
    if qualificacao:
        # Trunca para não exceder limite do WhatsApp
        q = qualificacao[:250]
        if len(qualificacao) > 250:
            q += "…"
        lines += ["", f"🤖 *IA:* {q}"]
    lines += ["", "Boa demo! 🚀"]
    return "\n".join(lines)
