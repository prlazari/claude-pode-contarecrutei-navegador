"""CLI das primitivas determinísticas da rotina demo-distribuicao.

Pensado para ser chamado pelo Claude Code (ou por humanos) via Bash. Cada
subcomando imprime JSON em stdout. A leitura do calendário (Google Calendar)
é feita pelo Claude via MCP — não está aqui. Tudo que toca
public.demo_atribuicoes (checagem de idempotência, escrita, contagem de
carga) e o envio de WhatsApp está aqui.

Exemplos:
    python -m demo_distribuicao.cli check-assignment --event-id abc123
    python -m demo_distribuicao.cli load-by-closer
    python -m demo_distribuicao.cli assign --event-id abc123 \
        --event-summary "[DEMO] Empresa X" --event-start 2026-07-02T14:30:00Z \
        --empresa "Empresa X" --criterio "menor carga 30d"
    python -m demo_distribuicao.cli send-whatsapp --closer Amanda --message "..."
    python -m demo_distribuicao.cli mark-notified --id 561
    python -m demo_distribuicao.cli telemetry --metrics '{...}' --summary "..."
"""

from __future__ import annotations

import argparse
import json
import sys

from . import config, notify, supabase_client
from .assignment import pick_closer
from .telemetry import TelemetryRun


def _out(obj) -> None:
    print(json.dumps(obj, ensure_ascii=False, indent=2, default=str))


def cmd_check_assignment(args) -> None:
    existing = supabase_client.get_existing_assignment(args.event_id)
    _out({"event_id": args.event_id, "existing": existing})


def cmd_load_by_closer(args) -> None:
    counts = supabase_client.load_by_closer(args.window_days)
    _out({"window_days": args.window_days, "load_by_closer": counts})


def cmd_assign(args) -> None:
    existing = supabase_client.get_existing_assignment(args.event_id)
    if existing:
        _out({"ok": True, "new": False, "row": existing})
        return
    counts = supabase_client.load_by_closer(config.WINDOW_LOAD_DAYS)
    closer, closer_email = pick_closer(counts)
    row = {
        "event_id": args.event_id,
        "event_summary": args.event_summary,
        "event_start": args.event_start,
        "empresa": args.empresa,
        "closer": closer,
        "closer_email": closer_email,
        "criterio": args.criterio or f"menor carga {config.WINDOW_LOAD_DAYS}d ({counts})",
        "notificado": False,
    }
    created = supabase_client.insert_assignment(row)
    _out({"ok": True, "new": True, "row": created})


def cmd_send_whatsapp(args) -> None:
    phone = config.CLOSER_PHONES.get(args.closer, "")
    result = notify.send_whatsapp(phone, args.message)
    _out(result)


def cmd_mark_notified(args) -> None:
    row = supabase_client.mark_notified(args.id)
    _out({"ok": True, "row": row})


def cmd_telemetry(args) -> None:
    run = TelemetryRun()
    if args.metrics:
        run.metrics.update(json.loads(args.metrics))
    if args.artifacts:
        run.artifacts.update(json.loads(args.artifacts))
    if args.errors:
        run.errors = json.loads(args.errors)
    _out(run.flush(summary=args.summary))


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="demo_distribuicao.cli")
    sub = p.add_subparsers(dest="cmd", required=True)

    ca = sub.add_parser("check-assignment", help="Verifica se o evento já tem closer atribuído")
    ca.add_argument("--event-id", required=True)
    ca.set_defaults(func=cmd_check_assignment)

    lc = sub.add_parser("load-by-closer", help="Carga por closer na janela (dedupe por event_id)")
    lc.add_argument("--window-days", type=int, default=config.WINDOW_LOAD_DAYS)
    lc.set_defaults(func=cmd_load_by_closer)

    asg = sub.add_parser("assign", help="Atribui um closer ao evento (idempotente por event_id)")
    asg.add_argument("--event-id", required=True)
    asg.add_argument("--event-summary", required=True)
    asg.add_argument("--event-start", required=True)
    asg.add_argument("--empresa")
    asg.add_argument("--criterio")
    asg.set_defaults(func=cmd_assign)

    wa = sub.add_parser("send-whatsapp", help="Envia WhatsApp via Evolution API (se configurado)")
    wa.add_argument("--closer", required=True, choices=list(config.CLOSERS))
    wa.add_argument("--message", required=True)
    wa.set_defaults(func=cmd_send_whatsapp)

    mn = sub.add_parser("mark-notified", help="Marca notificado=true numa linha de demo_atribuicoes")
    mn.add_argument("--id", type=int, required=True)
    mn.set_defaults(func=cmd_mark_notified)

    tl = sub.add_parser("telemetry", help="Grava run em task_executions")
    tl.add_argument("--metrics", help="JSON de métricas")
    tl.add_argument("--artifacts", help="JSON de artifacts")
    tl.add_argument("--errors", help="JSON (lista) de erros")
    tl.add_argument("--summary")
    tl.set_defaults(func=cmd_telemetry)

    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        args.func(args)
    except Exception as exc:  # noqa: BLE001 - CLI: erro vira JSON
        _out({"error": str(exc)})
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
