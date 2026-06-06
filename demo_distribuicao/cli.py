"""CLI da rotina demo-distribuicao.

Comandos:
  send-whatsapp   Envia mensagem WhatsApp via Evolution API/SSH
  format-message  Formata mensagem para o closer (stdout) — sem envio
  log-execution   Grava resultado em task_executions no Supabase
"""
import argparse
import json
import sys
from datetime import datetime, timezone

from .logger import log_execution
from .whatsapp import format_closer_message, send_message


def cmd_send_whatsapp(args: argparse.Namespace) -> None:
    result = send_message(phone=args.phone, message=args.message)
    print(json.dumps(result, ensure_ascii=False))
    sys.exit(0 if result["success"] else 1)


def cmd_format_message(args: argparse.Namespace) -> None:
    msg = format_closer_message(
        closer=args.closer,
        empresa=args.empresa,
        event_start_brt=args.event_start_brt,
        lead_phone=args.lead_phone or "",
        lead_email=args.lead_email or "",
        qualificacao=args.qualificacao or "",
        vagas_mes=args.vagas_mes or "",
        meet_link=args.meet_link or "",
    )
    print(msg)


def cmd_log_execution(args: argparse.Namespace) -> None:
    metrics = json.loads(args.metrics) if args.metrics else {}
    artifacts = json.loads(args.artifacts) if args.artifacts else {}
    errors = json.loads(args.errors) if args.errors else []
    started_at = (
        datetime.fromisoformat(args.started_at) if args.started_at else datetime.now(timezone.utc)
    )
    result = log_execution(
        status=args.status,
        summary=args.summary,
        metrics=metrics,
        artifacts=artifacts,
        errors=errors,
        started_at=started_at,
        duration_ms=args.duration_ms,
    )
    print(json.dumps(result, ensure_ascii=False))
    sys.exit(0 if result["success"] else 1)


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="python -m demo_distribuicao.cli",
        description="Ferramentas de distribuição de demos",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    # --- send-whatsapp ---
    p_wpp = sub.add_parser("send-whatsapp", help="Envia WhatsApp via Evolution/SSH")
    p_wpp.add_argument("--phone", required=True, help="Número do destinatário (qualquer formato)")
    p_wpp.add_argument("--message", required=True, help="Texto da mensagem")

    # --- format-message ---
    p_fmt = sub.add_parser("format-message", help="Gera mensagem formatada para closer (stdout)")
    p_fmt.add_argument("--closer", required=True)
    p_fmt.add_argument("--empresa", required=True)
    p_fmt.add_argument("--event-start-brt", required=True, help='Ex: "10/06/2026 09:30"')
    p_fmt.add_argument("--lead-phone", default="")
    p_fmt.add_argument("--lead-email", default="")
    p_fmt.add_argument("--qualificacao", default="")
    p_fmt.add_argument("--vagas-mes", default="")
    p_fmt.add_argument("--meet-link", default="")

    # --- log-execution ---
    p_log = sub.add_parser("log-execution", help="Grava execução em task_executions")
    p_log.add_argument(
        "--status",
        required=True,
        choices=["success", "partial", "failed", "skipped"],
    )
    p_log.add_argument("--summary", required=True)
    p_log.add_argument("--metrics", default="{}", help="JSON")
    p_log.add_argument("--artifacts", default="{}", help="JSON")
    p_log.add_argument("--errors", default="[]", help="JSON array")
    p_log.add_argument("--started-at", default="", help="ISO 8601")
    p_log.add_argument("--duration-ms", type=int, default=0)

    args = parser.parse_args()
    if args.cmd == "send-whatsapp":
        cmd_send_whatsapp(args)
    elif args.cmd == "format-message":
        cmd_format_message(args)
    elif args.cmd == "log-execution":
        cmd_log_execution(args)


if __name__ == "__main__":
    main()
