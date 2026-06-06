"""Lógica de atribuição de demos a closers."""
from __future__ import annotations

from typing import Optional

from .config import CLOSER_BY_EMAIL, CLOSER_BY_NAME, CLOSER_EMAILS, CLOSERS


def pick_closer_from_attendees(attendees: list[dict]) -> Optional[dict]:
    """Retorna o closer cujo e-mail está nos attendees do evento. None se não encontrado."""
    for att in attendees:
        email = att.get("email", "").lower()
        if email in CLOSER_EMAILS:
            return CLOSER_BY_EMAIL[email]
    return None


def pick_closer_from_title(title: str) -> Optional[dict]:
    """Detecta nome do closer no título do evento (ex: '[DEMO] MURILO + Empresa')."""
    title_lower = title.lower()
    for name_lower, closer in CLOSER_BY_NAME.items():
        if name_lower in title_lower:
            return closer
    return None


def pick_closer_by_load(load_map: dict[str, int]) -> dict:
    """
    Seleciona o closer com menor carga no período.

    load_map: {closer_name_lower: demo_count}
    Closers ausentes do mapa têm carga 0.
    Em empate, usa a ordem de CLOSERS (garantida e estável).
    """
    def carga(c: dict) -> int:
        return load_map.get(c["name"].lower(), 0)

    return min(CLOSERS, key=carga)


def assign(
    event_id: str,
    event_summary: str,
    attendees: list[dict],
    load_map: dict[str, int],
) -> tuple[dict, str]:
    """
    Decide qual closer recebe o evento.

    Retorna (closer_dict, criterio_str).
    Ordem de prioridade:
      1. Closer já nomeado no título
      2. Closer e-mail nos attendees
      3. Balanceamento de carga (menor carga no período)
    """
    # 1. Título pré-atribui
    closer = pick_closer_from_title(event_summary)
    if closer:
        return closer, f"calendar_pre_assigned; nome '{closer['name']}' no título"

    # 2. Attendee é closer
    closer = pick_closer_from_attendees(attendees)
    if closer:
        return closer, f"calendar_attendee; {closer['email']} já no evento"

    # 3. Load balancing
    closer = pick_closer_by_load(load_map)
    carga_atual = load_map.get(closer["name"].lower(), 0)
    return closer, f"balanceamento_carga; {closer['name']} menor carga no período ({carga_atual} demo{'s' if carga_atual != 1 else ''})"
