"""Configuração central: closers, Supabase, VPS/Evolution e Slack."""

from __future__ import annotations

import os

# ---------------------------------------------------------------------------
# Supabase (reutiliza o mesmo projeto claude-rotinas-log)
# ---------------------------------------------------------------------------
SUPABASE_PROJECT_REF = "vkvutasbuvmbhdbiwrzh"
SUPABASE_URL = os.environ.get("SUPABASE_URL", f"https://{SUPABASE_PROJECT_REF}.supabase.co")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY") or os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "")

TASK_ID = "demo-distribuicao-closers"

# ---------------------------------------------------------------------------
# VPS / Evolution API (WhatsApp)
# ---------------------------------------------------------------------------
# Modo SSH: Claude SSH no VPS e chama Evolution API local
VPS_HOST = os.environ.get("VPS_HOST", "")
VPS_USER = os.environ.get("VPS_USER", "root")
VPS_SSH_KEY = os.environ.get("VPS_SSH_KEY", "")  # caminho para chave privada

# Modo direto HTTPS: Evolution API exposta publicamente
EVOLUTION_API_URL = os.environ.get("EVOLUTION_API_URL", "")   # ex: https://evo.recrutei.com.br
EVOLUTION_API_KEY = os.environ.get("EVOLUTION_API_KEY", "")
EVOLUTION_INSTANCE = os.environ.get("EVOLUTION_INSTANCE", "recrutei")

# ---------------------------------------------------------------------------
# Slack (fallback quando WhatsApp indisponível)
# ---------------------------------------------------------------------------
SLACK_BOT_TOKEN = os.environ.get("SLACK_BOT_TOKEN", "")

# ---------------------------------------------------------------------------
# Closers roster
# WhatsApp: defina via env var (ex: CLOSER_WHATSAPP_CAMILA=5511999999999)
# ---------------------------------------------------------------------------
CLOSERS: list[dict] = [
    {
        "name": "Camila",
        "email": "camila.carvalho@recrutei.com.br",
        "slack_id": "U0ADH1080SE",
        "whatsapp": os.environ.get("CLOSER_WHATSAPP_CAMILA", ""),
        "active": True,
        "max_demos_week": 20,
    },
    {
        "name": "Daniel",
        "email": "daniel.ian@recrutei.com.br",
        "slack_id": "U0ADAK0C0FM",
        "whatsapp": os.environ.get("CLOSER_WHATSAPP_DANIEL", ""),
        "active": True,
        "max_demos_week": 20,
    },
    {
        "name": "Amanda",
        "email": "amanda.maria@recrutei.com.br",
        "slack_id": "U07JELRS6UV",
        "whatsapp": os.environ.get("CLOSER_WHATSAPP_AMANDA", ""),
        "active": True,
        "max_demos_week": 20,
    },
    {
        "name": "Murilo",
        "email": "murilo.correa@recrutei.com.br",
        "slack_id": "U01CBCV9B0T",
        "whatsapp": os.environ.get("CLOSER_WHATSAPP_MURILO", ""),
        "active": True,
        "max_demos_week": 20,
    },
    {
        "name": "Paulo",
        "email": "paulo@recrutei.com.br",
        "slack_id": "UMZ32NP1B",
        "whatsapp": os.environ.get("CLOSER_WHATSAPP_PAULO", ""),
        "active": False,  # Paulo: follow-ups apenas, não recebe demos novas
        "max_demos_week": 5,
    },
]

CLOSER_BY_EMAIL: dict[str, dict] = {c["email"]: c for c in CLOSERS}
CLOSER_BY_NAME: dict[str, dict] = {c["name"]: c for c in CLOSERS}
ACTIVE_CLOSERS: list[dict] = [c for c in CLOSERS if c["active"]]
