#!/usr/bin/env python3
"""
Evolucion mensual Meta Ads + Vambe: un KPI por fila, un mes por columna.

Meta (inversion, mensajes) se consulta en vivo mes a mes. Vambe viene de un JSON con los
totales de cada mes, obtenidos corriendo vambe_query.sql una vez por mes (ver SKILL.md).
El ultimo mes puede ser parcial (until antes de fin de mes).

Uso:
  python generate_monthly_evolution.py --account 4100755920144855 \
      --vambe data/vambe_carolina_varela_mensual_2026-06_2026-11.json
"""
import argparse
import calendar
import json
import mimetypes
import sys
from datetime import date
from pathlib import Path

SKILL_DIR = Path(__file__).parent
sys.path.insert(0, str(SKILL_DIR.parent / "reporte-cuenta"))
from generate_report import (  # noqa: E402
    ACCOUNT_OVERRIDES, LOGO_PATH, MONTHS_ES, MSG_ACTION, OUT_DIR, PROJECT_DIR,
    api_get, api_get_all, b64_data_uri, compact_money, extract_action, read_token, to_num,
)

TEMPLATE_PATH = SKILL_DIR / "evolution_template.html"
COUNTS = ("arrived", "booked", "attended", "no_show", "pending", "cancelled")


def div(a, b):
    return (a / b) if b else None


def month_label(since, until):
    """'Oct 2026' o, si el mes esta incompleto, '1–25 nov'."""
    if since.day == 1 and until.day == calendar.monthrange(until.year, until.month)[1]:
        return f"{MONTHS_ES[since.month][:3]} {since.year}"
    return f"{since.day}–{until.day} {MONTHS_ES[until.month][:3].lower()}"


def draft_summary(name, months):
    full = [m for m in months if not m["partial"]]
    first, last = full[0], full[-1]
    lines = [
        f"Entre {MONTHS_ES[date.fromisoformat(first['since']).month].lower()} y "
        f"{MONTHS_ES[date.fromisoformat(last['since']).month].lower()}, {name} pasó de "
        f"{first['messages']:,.0f} a {last['messages']:,.0f} mensajes al mes y de "
        f"{first['booked']} a {last['booked']} agendas."
    ]
    ranked = [m for m in full if m["cost_attended"]]
    if ranked:
        best = min(ranked, key=lambda m: m["cost_attended"])
        lines.append(
            f"El mejor mes fue <strong>{best['label']}</strong>: {best['attended']} asistencias a "
            f"{compact_money(best['cost_attended'])} cada una, con una tasa de asistencia del "
            f"{best['show_rate'] * 100:.0f}%."
        )
    cur = months[-1]
    if cur["partial"]:
        lines.append(
            f"En {cur['label']} van {cur['messages']:,.0f} mensajes, {cur['booked']} agendas y "
            f"{cur['attended']} asistencias ({cur['pending']} horas aún pendientes): sus números "
            f"todavía van a subir."
        )
    return " ".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--account", required=True, help="ID de cuenta (sin 'act_')")
    ap.add_argument("--vambe", required=True, help="JSON mensual de Vambe (ver SKILL.md)")
    ap.add_argument("--name", default=None)
    ap.add_argument("--logo", default=None)
    ap.add_argument("--analysis", default=None,
                    help="Fragmento HTML opcional que se muestra en una segunda pestaña")
    ap.add_argument("--analysis-title", default="Análisis", help="Nombre de esa pestaña")
    args = ap.parse_args()

    token = read_token()
    acct_id = args.account.replace("act_", "")
    vambe_path = Path(args.vambe)
    if not vambe_path.is_absolute():
        vambe_path = PROJECT_DIR / vambe_path
    vambe = json.loads(vambe_path.read_text(encoding="utf-8"))

    override = ACCOUNT_OVERRIDES.get(acct_id, {})
    acct = api_get(f"act_{acct_id}", {"fields": "name,currency"}, token)
    name = args.name or override.get("name") or acct.get("name") or f"act_{acct_id}"
    print(f"  Cuenta act_{acct_id} · evolución mensual · Meta + Vambe")

    months = []
    for v in vambe["months"]:
        since, until = date.fromisoformat(v["since"]), date.fromisoformat(v["until"])
        rows = api_get_all(
            f"act_{acct_id}/insights",
            {"level": "account", "time_range": json.dumps({"since": v["since"], "until": v["until"]}),
             "fields": "spend,actions"},
            token,
        )
        spend = sum(to_num(r.get("spend")) for r in rows)
        m = {
            "since": v["since"], "until": v["until"], "label": month_label(since, until),
            "partial": until.day != calendar.monthrange(until.year, until.month)[1],
            "spend": spend, "messages": sum(extract_action(r, MSG_ACTION) for r in rows),
            **{c: v[c] for c in COUNTS},
        }
        m["cost_booked"] = div(spend, m["booked"])
        m["cost_attended"] = div(spend, m["attended"])
        m["booked_rate"] = div(m["booked"], m["arrived"])
        m["show_rate"] = div(m["attended"], m["booked"])
        months.append(m)
        print(f"  {m['label']}: ${spend:,.0f} · {m['messages']:,.0f} mensajes · "
              f"{m['booked']} agendas · {m['attended']} asistencias")

    logo_file = args.logo or override.get("logo")
    logo_path = (PROJECT_DIR / "assets" / logo_file) if logo_file else LOGO_PATH
    logo = ""
    if logo_path.exists():
        mime = mimetypes.guess_type(str(logo_path))[0] or "image/jpeg"
        logo = b64_data_uri(logo_path.read_bytes(), mime)

    first, last = months[0], months[-1]
    until = date.fromisoformat(last["until"])
    period_label = (f"{MONTHS_ES[date.fromisoformat(first['since']).month]} a "
                    f"{MONTHS_ES[until.month].lower()} {until.year}")
    if last["partial"]:
        period_label += f" · {MONTHS_ES[until.month].lower()} hasta el {until.day}"
    data = {
        "account_name": name,
        "period_label": period_label,
        "logo": logo,
        "conclusions": draft_summary(name, months),
        "months": months,
        "vambe_extracted_at": vambe.get("extracted_at", ""),
    }
    if args.analysis:
        an_path = Path(args.analysis)
        if not an_path.is_absolute():
            an_path = PROJECT_DIR / an_path
        data["analysis"] = {"title": args.analysis_title, "html": an_path.read_text(encoding="utf-8")}
    html = TEMPLATE_PATH.read_text(encoding="utf-8").replace(
        "/*__DATA__*/{}", json.dumps(data, ensure_ascii=False))
    out_dir = OUT_DIR / f"{until.year:04d}-{until.month:02d}" / "html"
    out_dir.mkdir(parents=True, exist_ok=True)
    safe = "".join(c if c.isalnum() else "_" for c in name).strip("_")[:40]
    out = out_dir / f"reporte_{safe}_evolucion_{first['since'][:7]}_{last['until'][:7]}_meta_vambe.html"
    out.write_text(html, encoding="utf-8")
    print(f"  OK -> {out}")


if __name__ == "__main__":
    main()
