"""CLI das primitivas determinísticas da rotina ploomes-enrichment.

Pensado para ser chamado pelo Claude Code (ou por humanos) via Bash. Cada
subcomando imprime JSON em stdout.

Exemplos:
    python -m ploomes_enrichment.cli list-deals --deal-id 12345
    python -m ploomes_enrichment.cli list-deals --stage-ids 1,2,3 --owner-id 99
    python -m ploomes_enrichment.cli get-contact --contact-id 678
    python -m ploomes_enrichment.cli cnpj --cnpj 00.000.000/0001-91
    python -m ploomes_enrichment.cli cases --setor "Tecnologia"
    python -m ploomes_enrichment.cli vagas-mes --total 30
    python -m ploomes_enrichment.cli update-contact --contact-id 678 --updates '{"site":"x.com"}'
    python -m ploomes_enrichment.cli update-deal --deal-id 12345 --vagas-mes 10 --new-title "ACME"
    python -m ploomes_enrichment.cli telemetry --metrics '{...}' --summary "..."
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone

from . import brasilapi, cases, config, ploomes, vagas
from .telemetry import TelemetryRun


def _out(obj) -> None:
    print(json.dumps(obj, ensure_ascii=False, indent=2, default=str))


# --- build de filtros OData --------------------------------------------------

def _build_filter(args) -> str:
    if args.deal_id:
        return f"Id eq {args.deal_id}"
    clauses = [
        f"PipelineId eq {args.pipeline_id}",
        f"StatusId eq {args.status_id}",
    ]
    if args.stage_ids:
        ids = ",".join(s.strip() for s in args.stage_ids.split(","))
        clauses.append(f"StageId in ({ids})")
    if args.owner_id:
        clauses.append(f"OwnerId eq {args.owner_id}")
    if args.last_days:
        cutoff = (datetime.now(timezone.utc) - timedelta(days=args.last_days)).strftime(
            "%Y-%m-%dT%H:%M:%SZ"
        )
        field = "LastUpdateDate" if args.date_field == "update" else "CreateDate"
        clauses.append(f"{field} ge {cutoff}")
    return " and ".join(clauses)


# --- subcomandos -------------------------------------------------------------

def cmd_list_deals(args) -> None:
    deals = ploomes.get_deals(_build_filter(args), top=args.top)
    _out({"count": len(deals), "deals": deals})


def cmd_get_contact(args) -> None:
    contact = ploomes.get_contact(args.contact_id)
    _out(
        {
            "Id": contact.get("Id"),
            "Name": contact.get("Name"),
            "LegalName": contact.get("LegalName"),
            "Register": contact.get("Register"),
            "Website": contact.get("Website"),
            "filled": ploomes.filled_status(contact),
            "OtherProperties": contact.get("OtherProperties") or [],
        }
    )


def cmd_cnpj(args) -> None:
    _out(brasilapi.lookup(args.cnpj) or {"error": "CNPJ inválido ou não encontrado"})


def cmd_cases(args) -> None:
    picked = cases.pick_cases(args.setor, csv_path=args.csv_path)
    _out({"cases": picked, "text": cases.format_cases(picked)})


def cmd_vagas_mes(args) -> None:
    vm = vagas.vagas_mes(args.total)
    _out({"vagas_mes": vm, "tag_id": vagas.tag_for(vm)})


def cmd_update_contact(args) -> None:
    updates = json.loads(args.updates)
    contact = ploomes.get_contact(args.contact_id)
    body = ploomes.build_contact_patch(contact, updates)
    unresolved = body.get("_unresolved_fields", [])
    skipped = [k for k in updates if ploomes.filled_status(contact).get(k)]
    if args.dry_run:
        _out({"dry_run": True, "patch": body, "unresolved": unresolved, "skipped_filled": skipped})
        return
    result = ploomes.patch_contact(args.contact_id, body)
    n_fields = len([k for k in body if k != "OtherProperties" and not k.startswith("_")])
    n_fields += len(body.get("OtherProperties", [])) - len(contact.get("OtherProperties") or [])
    _out(
        {
            "ok": True,
            "campos_preenchidos": max(n_fields, 0),
            "skipped_filled": skipped,
            "unresolved": unresolved,
        }
    )


def cmd_update_deal(args) -> None:
    filt = f"Id eq {args.deal_id}"
    deals = ploomes.get_deals(filt, top=1)
    if not deals:
        _out({"error": f"deal {args.deal_id} não encontrado"})
        return
    deal = deals[0]
    body = ploomes.build_deal_patch(deal, args.vagas_mes)
    if body.pop("_rename_title", False):
        if args.new_title:
            body["Title"] = args.new_title
    if args.dry_run:
        _out({"dry_run": True, "patch": body})
        return
    result = ploomes.patch_deal(args.deal_id, body)
    _out({"ok": True, "patch": body})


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
    p = argparse.ArgumentParser(prog="ploomes_enrichment.cli")
    sub = p.add_subparsers(dest="cmd", required=True)

    ld = sub.add_parser("list-deals", help="Lista deals por filtro OData")
    ld.add_argument("--deal-id", type=int)
    ld.add_argument("--pipeline-id", type=int, default=config.DEFAULT_PIPELINE_ID)
    ld.add_argument("--status-id", type=int, default=config.DEFAULT_STATUS_ID)
    ld.add_argument("--stage-ids", help="lista separada por vírgula")
    ld.add_argument("--owner-id", type=int)
    ld.add_argument("--last-days", type=int)
    ld.add_argument("--date-field", choices=["create", "update"], default="create")
    ld.add_argument("--top", type=int, default=300)
    ld.set_defaults(func=cmd_list_deals)

    gc = sub.add_parser("get-contact", help="Busca contato + OtherProperties")
    gc.add_argument("--contact-id", type=int, required=True)
    gc.set_defaults(func=cmd_get_contact)

    cn = sub.add_parser("cnpj", help="Consulta CNPJ na BrasilAPI")
    cn.add_argument("--cnpj", required=True)
    cn.set_defaults(func=cmd_cnpj)

    cs = sub.add_parser("cases", help="2 cases do mesmo setor (CSV local)")
    cs.add_argument("--setor", required=True)
    cs.add_argument("--csv-path")
    cs.set_defaults(func=cmd_cases)

    vm = sub.add_parser("vagas-mes", help="Calcula vagas/mês e tag de faixa")
    vm.add_argument("--total", type=int, required=True, help="total de vagas abertas")
    vm.set_defaults(func=cmd_vagas_mes)

    uc = sub.add_parser("update-contact", help="PATCH no contato (preserva campos)")
    uc.add_argument("--contact-id", type=int, required=True)
    uc.add_argument("--updates", required=True, help="JSON com chaves lógicas")
    uc.add_argument("--dry-run", action="store_true")
    uc.set_defaults(func=cmd_update_contact)

    ud = sub.add_parser("update-deal", help="PATCH no deal (título + tag)")
    ud.add_argument("--deal-id", type=int, required=True)
    ud.add_argument("--vagas-mes", type=float)
    ud.add_argument("--new-title", help="novo título se começava com 'Empresa de X'")
    ud.add_argument("--dry-run", action="store_true")
    ud.set_defaults(func=cmd_update_deal)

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
