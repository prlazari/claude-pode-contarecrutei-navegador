"""Configuração de closers e APIs para distribuição de demos."""
import os

# Perfis dos closers: email é a chave de identificação no Google Calendar
CLOSERS = [
    {
        "name": "Camila",
        "email": "camila.carvalho@recrutei.com.br",
        "whatsapp": os.getenv("CLOSER_WHATSAPP_CAMILA", ""),
        "max_demos_semana": 10,
    },
    {
        "name": "Murilo",
        "email": "murilo.correa@recrutei.com.br",
        "whatsapp": os.getenv("CLOSER_WHATSAPP_MURILO", ""),
        "max_demos_semana": 10,
    },
    {
        "name": "Daniel",
        "email": "daniel.ian@recrutei.com.br",
        "whatsapp": os.getenv("CLOSER_WHATSAPP_DANIEL", ""),
        "max_demos_semana": 10,
    },
    {
        "name": "Amanda",
        "email": "amanda.maria@recrutei.com.br",
        "whatsapp": os.getenv("CLOSER_WHATSAPP_AMANDA", ""),
        "max_demos_semana": 10,
    },
]

CLOSER_EMAILS = {c["email"] for c in CLOSERS}
CLOSER_BY_EMAIL = {c["email"]: c for c in CLOSERS}
CLOSER_BY_NAME = {c["name"].lower(): c for c in CLOSERS}

# Supabase (reutiliza vars do ploomes-enrichment)
SUPABASE_URL = os.getenv("SUPABASE_URL", "https://vkvutasbuvmbhdbiwrzh.supabase.co")
SUPABASE_KEY = os.getenv("SUPABASE_KEY", "")

# Evolution API via SSH
EVOLUTION_VPS_HOST = os.getenv("EVOLUTION_VPS_HOST", "")
EVOLUTION_VPS_USER = os.getenv("EVOLUTION_VPS_USER", "root")
EVOLUTION_VPS_PORT = os.getenv("EVOLUTION_VPS_PORT", "22")
EVOLUTION_VPS_KEY_PATH = os.getenv("EVOLUTION_VPS_KEY_PATH", "~/.ssh/id_rsa")
EVOLUTION_API_KEY = os.getenv("EVOLUTION_API_KEY", "")
EVOLUTION_INSTANCE = os.getenv("EVOLUTION_INSTANCE", "")
# Porta local onde o Evolution escuta no VPS (tipicamente 8080)
EVOLUTION_API_PORT = os.getenv("EVOLUTION_API_PORT", "8080")

TASK_ID = "demo-distribuicao"
