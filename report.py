"""Offline Google Business Profile monthly report."""
import argparse
import calendar
import json
from datetime import date
from html import escape
from pathlib import Path

LABELS = {
    "BUSINESS_DIRECTION_REQUESTS": "Solicitudes de indicaciones",
    "WEBSITE_CLICKS": "Clics al sitio web",
    "CALL_CLICKS": "Clics en llamar",
    "BUSINESS_BOOKINGS": "Reservas",
}

def extract(data):
    result = {}
    for group in data["multiDailyMetricTimeSeries"]:
        for series in group["dailyMetricTimeSeries"]:
            metric = series["dailyMetric"]
            if metric not in LABELS:
                continue
            for point in series["timeSeries"].get("datedValues", []):
                day = date(**point["date"])
                value = str(point.get("value", 0))
                bucket = result.setdefault(metric, {})
                if day in bucket or not value.isdecimal():
                    raise ValueError(f"Duplicate or invalid count for {metric} on {day}")
                bucket[day] = int(value)
    if not result:
        raise ValueError("No supported daily data")
    return result

def render(data, name, month):
    first = date.fromisoformat(month + "-01")
    days = calendar.monthrange(first.year, first.month)[1]
    cards = []
    for metric, series in extract(data).items():
        values = [series.get(first.replace(day=i)) for i in range(1, days+1)]
        known = [v for v in values if v is not None]
        if not known:
            continue
        peak = max(known) or 1
        bars = ""
        for i, v in enumerate(values, 1):
            height = 100*v/peak if v else 3
            color = "#087f75" if v is not None else "#d19a39"
            bars += f'<i title="{i} · {v if v is not None else "Sin dato"}" style="height:{height}%;background:{color}"></i>'
        status = "Mes completo" if len(known)==days else f"Parcial · {len(known)}/{days} días"
        cards.append(f'<section>{LABELS[metric]}<h2>{sum(known):,}</h2><div>{bars}</div><small>{status}</small></section>')
    if not cards:
        raise ValueError("No data in requested month")
    return f"""<!doctype html><html lang="es"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(name)} · {month}</title>
<style>
body{{background:#eff5f4;color:#163340;font:17px system-ui;max-width:800px;margin:5% auto;padding:20px}}
main{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr));gap:16px}}
section{{background:white;padding:22px;border:1px solid #cddeda;border-radius:16px;break-inside:avoid}}
h2{{font-size:42px;margin:8px 0}}div{{height:80px;display:flex;align-items:end;gap:3px;margin:15px 0}}
i{{flex:1;border-radius:3px;print-color-adjust:exact}}small,p{{color:#45636b;font-size:14px}}
</style><body><strong>PERFIL DE GOOGLE · {month}</strong><h1>{escape(name)}</h1>
<main>{''.join(cards)}</main><p>Cada barra representa un día, desde el día 1. El ámbar indica días sin datos.
Cada gráfica usa su propia escala. Los clics en llamar indican intentos de contacto.</p></body></html>"""

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("source", "name", "month"):
        parser.add_argument(arg)
    args = parser.parse_args()
    content = json.loads(Path(args.source).read_text(encoding="utf-8"))
    print(render(content, args.name, args.month))
