"""CLI da rotina de distribuição de demos.

Subcomandos:
  distribute      Lê eventos JSON, atribui closers, grava no DB e notifica.
  notify-pending  Re-envia notificações para atribuições ainda pendentes.
  check-load      Exibe carga atual dos closers.
"""

from __future__ import annotations

import json
import sys
import time
from typing import Any

import click

from . import assigner, config, db, notifier


# ---------------------------------------------------------------------------
# distribute
# ---------------------------------------------------------------------------

@click.command("distribute")
@click.option(
    "--events-json",
    type=click.Path(exists=True),
    required=True,
    help="Arquivo JSON com lista de eventos do Google Calendar (formato MCP).",
)
@click.option("--dry-run", is_flag=True, default=False, help="Simula sem gravar no DB.")
def distribute(events_json: str, dry_run: bool) -> None:
    """Distribui demos não atribuídas para closers e envia notificações."""
    t0 = time.time()
    errors: list[dict] = []
    stats: dict[str, Any] = {
        "demos_encontradas": 0,
        "novas_atribuicoes": 0,
        "notificados_whatsapp": 0,
        "notificados_slack": 0,
        "artifacts": {"event_ids_novos": [], "closers_breakdown": {}},
    }

    # Carrega eventos
    with open(events_json) as f:
        raw = json.load(f)
    events = raw if isinstance(raw, list) else raw.get("events", [])
    stats["demos_encontradas"] = len(events)

    if not events:
        click.echo(json.dumps({"status": "skipped", "message": "Nenhum evento na entrada."}))
        _log_run("skipped", stats, errors, int((time.time() - t0) * 1000), dry_run)
        return

    # Estado atual do DB
    try:
        already_assigned = db.get_assigned_event_ids()
        week_load = db.get_week_load()
    except Exception as e:
        click.echo(json.dumps({"status": "failed", "error": str(e)}), err=True)
        sys.exit(1)

    # Calcula atribuições novas
    assignments = assigner.build_assignments(events, already_assigned, week_load)
    stats["novas_atribuicoes"] = len(assignments)

    if not assignments:
        click.echo(json.dumps({
            "status": "skipped",
            "message": "Todos os eventos já estão atribuídos.",
            "demos_encontradas": stats["demos_encontradas"],
        }))
        _log_run("skipped", stats, errors, int((time.time() - t0) * 1000), dry_run)
        return

    results = []
    for row in assignments:
        if dry_run:
            click.echo(f"[DRY-RUN] Atribuiria: {row['event_summary']} → {row['closer']}")
            results.append({"row": row, "notif": {"method": "dry-run"}})
            continue

        # Insere no DB
        try:
            inserted = db.insert_assignment(row)
            row_id = inserted.get("id")
        except Exception as e:
            errors.append({"context": row.get("event_id", "?"), "message": f"DB insert: {e}"})
            continue

        # Notifica
        notif = notifier.notify(row)
        if notif["success"]:
            method = notif["method"]
            try:
                db.mark_notified(row_id, method)
            except Exception as e:
                errors.append({"context": row.get("event_id"), "message": f"mark_notified: {e}"})

            if "Slack" in method:
                stats["notificados_slack"] += 1
            else:
                stats["notificados_whatsapp"] += 1
        else:
            errors.append({
                "context": row.get("event_id"),
                "message": f"Notificação falhou: {notif['error']}",
            })

        # Breakdown por closer
        closer = row["closer"]
        bd = stats["artifacts"]["closers_breakdown"]
        bd[closer] = bd.get(closer, 0) + 1
        stats["artifacts"]["event_ids_novos"].append(row["event_id"])
        results.append({"row": row, "notif": notif})

    status = "success" if not errors else ("partial" if results else "failed")
    duration_ms = int((time.time() - t0) * 1000)
    _log_run(status, stats, errors, duration_ms, dry_run)

    output = {
        "status": status,
        "novas_atribuicoes": stats["novas_atribuicoes"],
        "notificados_whatsapp": stats["notificados_whatsapp"],
        "notificados_slack": stats["notificados_slack"],
        "falhas": len(errors),
        "breakdown": stats["artifacts"]["closers_breakdown"],
        "errors": errors,
    }
    click.echo(json.dumps(output, ensure_ascii=False, indent=2))


# ---------------------------------------------------------------------------
# notify-pending
# ---------------------------------------------------------------------------

@click.command("notify-pending")
@click.option("--dry-run", is_flag=True, default=False)
def notify_pending(dry_run: bool) -> None:
    """Re-envia notificações para atribuições futuras ainda com notificado=false."""
    t0 = time.time()
    errors: list[dict] = []

    try:
        pending = db.get_pending_notifications()
    except Exception as e:
        click.echo(json.dumps({"status": "failed", "error": str(e)}), err=True)
        sys.exit(1)

    if not pending:
        click.echo(json.dumps({"status": "skipped", "message": "Nenhuma notificação pendente."}))
        return

    sent_wapp = sent_slack = 0
    for row in pending:
        if dry_run:
            click.echo(f"[DRY-RUN] Notificaria: {row.get('event_summary')} → {row.get('closer')}")
            continue

        notif = notifier.notify(row)
        if notif["success"]:
            method = notif["method"]
            try:
                db.mark_notified(row["id"], method)
            except Exception as e:
                errors.append({"context": row.get("event_id"), "message": str(e)})
            if "Slack" in method:
                sent_slack += 1
            else:
                sent_wapp += 1
        else:
            errors.append({
                "context": row.get("event_id"),
                "message": f"Notificação falhou: {notif['error']}",
            })

    duration_ms = int((time.time() - t0) * 1000)
    output = {
        "status": "success" if not errors else "partial",
        "pendentes_encontrados": len(pending),
        "notificados_whatsapp": sent_wapp,
        "notificados_slack": sent_slack,
        "falhas": len(errors),
        "errors": errors,
        "duration_ms": duration_ms,
    }
    click.echo(json.dumps(output, ensure_ascii=False, indent=2))


# ---------------------------------------------------------------------------
# check-load
# ---------------------------------------------------------------------------

@click.command("check-load")
def check_load() -> None:
    """Exibe carga atual de demos futuras por closer."""
    try:
        load = db.get_week_load()
    except Exception as e:
        click.echo(json.dumps({"error": str(e)}), err=True)
        sys.exit(1)
    click.echo(json.dumps(load, ensure_ascii=False, indent=2))


# ---------------------------------------------------------------------------
# Grupo principal
# ---------------------------------------------------------------------------

@click.group()
def main() -> None:
    """Distribuição automática de demos para closers — Recrutei."""


main.add_command(distribute)
main.add_command(notify_pending)
main.add_command(check_load)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _log_run(
    status: str,
    stats: dict,
    errors: list,
    duration_ms: int,
    dry_run: bool,
) -> None:
    if dry_run:
        return
    try:
        db.log_run(status, stats, errors, duration_ms)
    except Exception as e:
        click.echo(f"[WARN] Telemetria falhou: {e}", err=True)


if __name__ == "__main__":
    main()
