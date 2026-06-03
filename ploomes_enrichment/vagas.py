"""Cálculo de vagas/mês e da faixa de tag correspondente."""

from __future__ import annotations

from . import config


def vagas_mes(total_vagas_abertas: int) -> float:
    """Vagas/mês = total de vagas abertas no portal ÷ 3."""
    if total_vagas_abertas is None or total_vagas_abertas < 0:
        return 0.0
    return round(total_vagas_abertas / config.VAGAS_MES_DIVISOR, 2)


def tag_for(vagas_mes_value: float) -> int | None:
    return config.vagas_mes_tag(vagas_mes_value)
