"""Configuração central da rotina de enriquecimento Ploomes.

Todos os identificadores fixos (chaves de campos customizados, tags, IDs de
pipeline) vivem aqui. As chaves de OtherProperties são reconhecidas por
*prefixo* — a especificação fornece apenas o início do GUID
(ex.: ``contact_0CBE435C-…``) e o Ploomes devolve o GUID completo. Casar por
prefixo evita ter de descobrir/manter o GUID inteiro.
"""

from __future__ import annotations

import os

# --- Ploomes -----------------------------------------------------------------

PLOOMES_BASE_URL = os.environ.get("PLOOMES_BASE_URL", "https://public-api2.ploomes.com")
PLOOMES_API_KEY = os.environ.get("PLOOMES_API_KEY", "")

# Pipeline/etapa padrão para operação em lote (ver "Modos de uso").
DEFAULT_PIPELINE_ID = 40023569
DEFAULT_STATUS_ID = 1  # negócios em aberto

# --- Campos customizados do contato (OtherProperties) ------------------------
# Casados por prefixo de FieldKey. Mantenha o prefixo o mais longo possível
# para evitar colisão entre campos.
CONTACT_FIELD_PREFIXES = {
    "linkedin": "contact_0CBE435C",
    "portal_vagas": "contact_73D45596",
    "resumo_negocios": "contact_744919F6",
    "noticias_ia": "contact_BF09F4C7",
    "ultimas_vagas": "contact_8E8F97E8",
    "cases_uteis": "contact_F6F1CB2B",
    "vagas_mes": "contact_8B2DD3AB",
}

# Campo numérico (DecimalValue) — os demais são texto (StringValue/BigStringValue).
CONTACT_DECIMAL_FIELDS = {"vagas_mes"}

# Limite de caracteres para campos de texto livre.
TEXT_FIELD_MAX_CHARS = {
    "resumo_negocios": 250,
    "noticias_ia": 250,
    "ultimas_vagas": 250,
}

# Campos nativos do contato (não OtherProperties).
# CNPJ vai SEMPRE em "Register" — "CNPJ" é read-only.
CONTACT_NATIVE_FIELDS = {
    "cnpj": "Register",
    "razao_social": "LegalName",
    "nome_real": "Name",
    "site": "Website",
}

# --- Tags de vagas/mês no deal ----------------------------------------------
# (mínimo, máximo_inclusive, tag_id). ``None`` no máximo = sem teto.
VAGAS_MES_TAGS = [
    (1, 5, 90007347),
    (6, 10, 90007348),
    (11, 15, 90007349),
    (16, 20, 90007350),
    (21, 30, 90007351),
    (31, 50, 90007352),
    (51, 80, 90007353),
    (81, 100, 90007354),
    (101, None, 90007355),
]

# --- Portal de vagas: ordem de fallback de busca -----------------------------
PORTAL_FALLBACK_ORDER = [
    "gupy",
    "solides",
    "inhire",
    "pandape",
    "quickin",
    "/carreiras",
    "/trabalhe-conosco",
    "linkedin/jobs",
]

# Divisor para estimar vagas/mês a partir do total de vagas abertas no portal.
VAGAS_MES_DIVISOR = 3

# --- Cases úteis (CSV local) -------------------------------------------------
CASES_CSV_PATH = os.environ.get(
    "CASES_CSV_PATH",
    "/Users/prlazari/Claude Code/carol-agent/data/Base_de_clientes.csv",
)
CASES_EXCLUDE_STATUS = "Contrato Vencido"
CASES_COUNT = 2  # 2 clientes do mesmo setor com NPS mais alto

# --- Telemetria (Supabase) ---------------------------------------------------
SUPABASE_PROJECT_REF = "vkvutasbuvmbhdbiwrzh"  # claude-rotinas-log
SUPABASE_URL = os.environ.get(
    "SUPABASE_URL", f"https://{SUPABASE_PROJECT_REF}.supabase.co"
)
SUPABASE_KEY = os.environ.get("SUPABASE_KEY") or os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "")
TELEMETRY_TASK_ID = "ploomes-enrichment"


def vagas_mes_tag(vagas_mes: float) -> int | None:
    """Retorna o TagId correspondente à faixa de vagas/mês (arredondado)."""
    if vagas_mes is None:
        return None
    n = int(round(vagas_mes))
    if n < 1:
        return None
    for lo, hi, tag in VAGAS_MES_TAGS:
        if n >= lo and (hi is None or n <= hi):
            return tag
    return None
