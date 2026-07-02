"""Escolha de closer por menor carga (proxy de disponibilidade)."""

from __future__ import annotations

from . import config


def pick_closer(load_by_closer: dict[str, int]) -> tuple[str, str]:
    """Retorna (nome, email) do closer com menor carga no roster fixo.

    Empate é resolvido pela ordem de config.CLOSERS (determinístico).
    """
    best_name = min(config.CLOSERS, key=lambda name: (load_by_closer.get(name, 0), list(config.CLOSERS).index(name)))
    return best_name, config.CLOSERS[best_name]
