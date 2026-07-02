"""Configuração central da rotina de distribuição de demos para closers."""

from __future__ import annotations

import os

# --- Calendário -----------------------------------------------------------
CALENDAR_ID = os.environ.get("DEMO_CALENDAR_ID", "recrutei.oficial@gmail.com")

# Janela padrão de busca de eventos futuros.
WINDOW_DAYS = int(os.environ.get("DEMO_WINDOW_DAYS", "16"))

# Prefixos de título considerados demo real. Qualquer outro título (ex.:
# "[BATE PAPO] ...") é ignorado como falso-positivo.
DEMO_TITLE_PREFIXES = ("[DEMO]", "[DEMO RECRUTEI]", "[Demo]")

# --- Roster de closers ------------------------------------------------------
# Nenhuma fonte de "disponibilidade/capacidade" existe hoje (sem tabela de
# closers). O roster é fixo e a distribuição usa menor carga nos últimos
# WINDOW_LOAD_DAYS dias como proxy de disponibilidade. Se uma fonte real de
# disponibilidade/capacidade surgir, substitua este roster por uma consulta.
CLOSERS = {
    "Amanda": "amanda.maria@recrutei.com.br",
    "Camila": "camila.carvalho@recrutei.com.br",
    "Daniel": "daniel.ian@recrutei.com.br",
    "Murilo": "murilo.correa@recrutei.com.br",
}

WINDOW_LOAD_DAYS = int(os.environ.get("DEMO_LOAD_WINDOW_DAYS", "30"))

# --- Supabase (claude-rotinas-log) — telemetria + tabela demo_atribuicoes --
SUPABASE_PROJECT_REF = "vkvutasbuvmbhdbiwrzh"
SUPABASE_URL = os.environ.get("SUPABASE_URL", f"https://{SUPABASE_PROJECT_REF}.supabase.co")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY") or os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "")
TELEMETRY_TASK_ID = "demo-distribuicao"

# --- WhatsApp via Evolution API (VPS) --------------------------------------
# Historicamente indisponível neste ambiente (sem SSH, sem estas envs) desde
# ~06/06. Quando ausentes, a rotina deve usar o fallback Slack (DM ao closer
# + resumo em #resumo-demos) documentado no SKILL.md.
EVOLUTION_API_URL = os.environ.get("EVOLUTION_API_URL", "")
EVOLUTION_API_KEY = os.environ.get("EVOLUTION_API_KEY", "")
EVOLUTION_INSTANCE = os.environ.get("EVOLUTION_INSTANCE", "")

# Telefones dos closers para WhatsApp (não há fonte confiável hoje).
CLOSER_PHONES = {
    "Amanda": os.environ.get("CLOSER_PHONE_AMANDA", ""),
    "Camila": os.environ.get("CLOSER_PHONE_CAMILA", ""),
    "Daniel": os.environ.get("CLOSER_PHONE_DANIEL", ""),
    "Murilo": os.environ.get("CLOSER_PHONE_MURILO", ""),
}
