"""Rotina de enriquecimento de leads no CRM Ploomes.

Pacote com as primitivas determinísticas (API Ploomes, BrasilAPI, cases via
CSV, cálculo de vagas/mês, telemetria Supabase). A parte de pesquisa web é
conduzida pelo Claude Code, conforme a skill `ploomes-enrichment`.
"""

__all__ = ["config", "ploomes", "brasilapi", "cases", "telemetry", "vagas"]
