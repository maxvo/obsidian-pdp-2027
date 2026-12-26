"""Gera duas visões de Roadmap Gantt 2027 a partir da mesma fonte de verdade (010_foco -> 040_entrega):
  1. 00_Roadmap_Gantt_2027.canvas  — Gantt nativo no Obsidian Canvas (cards clicáveis)
  2. exports/roadmap_2027.html     — Gantt interativo standalone (100% offline, pronto para apresentar fora do Obsidian)

Uso:
  python scripts/gerar_roadmap_gantt.py
"""

import calendar
import datetime
import hashlib
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT_CANVAS = ROOT / "00_Roadmap_Gantt_2027.canvas"
OUTPUT_HTML = ROOT / "exports" / "roadmap_2027.html"

YEAR = 2027
TIMELINE_START = datetime.date(YEAR, 1, 1)
TIMELINE_END = datetime.date(YEAR, 12, 31)
TOTAL_DAYS = (TIMELINE_END - TIMELINE_START).days + 1  # 365

# Canvas layout constants (aligned to 20px grid)
PX_PER_DAY = 10
TIMELINE_W = TOTAL_DAYS * PX_PER_DAY  # 3650 px
LABEL_X = -420
LABEL_W = 380
CARD_H = 96
MIN_CARD_W = 240
SUBROW_GAP = 16
LANE_PAD_Y = 36
LANE_GAP = 56
HEADER_Q_Y = -200
HEADER_M_Y = -124

MONTH_NAMES_PT = [
    "Jan", "Fev", "Mar", "Abr", "Mai", "Jun",
    "Jul", "Ago", "Set", "Out", "Nov", "Dez",
]

PALETTE = {
    "group": "#64748B",        # Slate 500
    "header": "#475569",       # Slate 600
    "month": "#64748B",        # Slate 500
    "milestone": "#D97706",    # Amber 600 (July Databricks anchor)
    "foco": "#6366F1",         # Indigo 500
    "entrega": "#10B981",      # Emerald 500
    "estudo": "#8B5CF6",       # Violet 500
    "certificacao": "#EC4899", # Pink 500
}

STATUS_META = {
    "done": ("✅", "Concluído"),
    "in-progress": ("🔄", "Em andamento"),
    "dropped": ("⛔", "Cancelado"),
    "backlog": ("📋", "Backlog"),
}

TIPO_META = {
    "estudo": ("📚", "Estudo", PALETTE["estudo"]),
    "certificacao": ("🏅", "Certificação", PALETTE["certificacao"]),
    "entrega": ("🎯", "Entrega", PALETTE["entrega"]),
}


def make_id(seed: str) -> str:
    return hashlib.sha256(seed.encode("utf-8")).hexdigest()[:16]


def parse_note(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?(.*)$", text, re.S)
    if not m:
        return {}, text
    raw_fm, body = m.group(1), m.group(2)
    fm: dict = {}
    current_key = None
    for raw_line in raw_fm.splitlines():
        if not raw_line.strip() or raw_line.strip().startswith("#"):
            continue
        list_m = re.match(r"^\s+-\s+(.*)$", raw_line)
        if list_m and current_key:
            val = list_m.group(1).strip().strip('"').strip("'")
            if not isinstance(fm.get(current_key), list):
                fm[current_key] = []
            fm[current_key].append(val)
            continue
        kv_m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", raw_line)
        if kv_m:
            key = kv_m.group(1).strip()
            val = kv_m.group(2).strip().strip('"').strip("'")
            current_key = key
            fm[key] = val if val != "" else None
    return fm, body.strip()


def extract_link(val) -> str:
    if not val:
        return ""
    raw = val[0] if isinstance(val, list) else str(val)
    m = re.search(r"\[\[([^\]|#]+)", raw)
    return m.group(1).strip() if m else ""


def parse_date(val) -> datetime.date | None:
    if not val:
        return None
    try:
        return datetime.date.fromisoformat(str(val).strip())
    except ValueError:
        return None


def extract_summary_and_checklist(body: str) -> tuple[str, list[dict]]:
    """Extract first descriptive paragraph (Objective/Outcome) and checklist items."""
    summary_lines = []
    in_summary = False
    for line in body.splitlines():
        s = line.strip()
        if s.startswith("## Objetivo do Estudo") or s.startswith("> [!important]"):
            in_summary = True
            continue
        if in_summary:
            if s.startswith("## "):
                break
            if s:
                summary_lines.append(re.sub(r"^>\s*", "", s))
    summary = " ".join(summary_lines).strip()
    summary = re.sub(r"\*\*([^*]+)\*\*", r"\1", summary)
    summary = re.sub(r"\*([^*]+)\*", r"\1", summary)

    checklist = []
    for line in body.splitlines():
        m = re.match(r"^\s*-\s+\[([ xX])\]\s+(.+)$", line)
        if m:
            txt = re.sub(r"\*\*([^*]+)\*\*", r"\1", m.group(2).strip())
            checklist.append({"done": m.group(1).lower() == "x", "text": txt})
    return summary, checklist


def load_vault_data() -> dict:
    focos = []
    for p in sorted((ROOT / "010_foco").glob("*.md")):
        fm, _ = parse_note(p)
        focos.append({
            "basename": p.stem,
            "codigo": fm.get("codigo") or "",
            "pilar": fm.get("pilar") or p.stem,
            "display": re.sub(r"^\d+\.\d+_", "", p.stem),
        })
    focos.sort(key=lambda x: (x["codigo"], x["basename"]))

    objetivos = {}
    for p in sorted((ROOT / "020_objetivo").glob("*.md")):
        fm, _ = parse_note(p)
        objetivos[p.stem] = {
            "basename": p.stem,
            "codigo": fm.get("codigo") or "",
            "foco": extract_link(fm.get("foco")),
        }

    resultados = {}
    for p in sorted((ROOT / "030_resultado").glob("*.md")):
        fm, _ = parse_note(p)
        obj_name = extract_link(fm.get("objetivo"))
        resultados[p.stem] = {
            "basename": p.stem,
            "codigo": fm.get("codigo") or "",
            "objetivo": obj_name,
            "objetivo_codigo": objetivos.get(obj_name, {}).get("codigo", ""),
        }

    entregas = []
    for p in sorted((ROOT / "040_entrega").glob("*.md")):
        fm, body = parse_note(p)
        res_name = extract_link(fm.get("resultado"))
        res_info = resultados.get(res_name, {})
        sd = parse_date(fm.get("startDate"))
        dd = parse_date(fm.get("dueDate"))
        summary, checklist = extract_summary_and_checklist(body)
        entregas.append({
            "basename": p.stem,
            "pilar": fm.get("pilar") or "",
            "trilha": fm.get("trilha") or "",
            "tipo": fm.get("tipo") or "entrega",
            "prioridade": fm.get("prioridade") or "",
            "status": fm.get("status") or "backlog",
            "quarter": fm.get("quarter") or "",
            "startDate": sd.isoformat() if sd else "",
            "dueDate": dd.isoformat() if dd else "",
            "start_obj": sd,
            "due_obj": dd,
            "resultado": res_name,
            "kr_codigo": res_info.get("codigo", ""),
            "objetivo": res_info.get("objetivo", ""),
            "summary": summary,
            "checklist": checklist,
        })

    return {"focos": focos, "entregas": entregas}


def date_to_x(d: datetime.date) -> int:
    clamped = max(TIMELINE_START, min(TIMELINE_END, d))
    return (clamped - TIMELINE_START).days * PX_PER_DAY


def build_gantt_canvas(data: dict) -> dict:
    focos = data["focos"]
    entregas = data["entregas"]

    group_nodes = []
    card_nodes = []

    # 1. Top-left legend card
    card_nodes.append({
        "id": make_id("gantt:title"),
        "type": "text",
        "x": LABEL_X,
        "y": HEADER_Q_Y,
        "width": LABEL_W,
        "height": 130,
        "color": PALETTE["foco"],
        "text": (
            "### 🗓️ Roadmap Gantt 2027\n"
            "📚 `estudo` (Violeta) · 🏅 `certificação` (Pink) · 🎯 `entrega` (Esmeralda)\n"
            "🚀 Âncora: **Julho/2027 (Databricks)**"
        ),
    })

    # 2. Quarter headers (Q1..Q4)
    quarters = [
        ("Q1", datetime.date(YEAR, 1, 1), datetime.date(YEAR, 3, 31), "Q1 · Jan–Mar"),
        ("Q2", datetime.date(YEAR, 4, 1), datetime.date(YEAR, 6, 30), "Q2 · Abr–Jun"),
        ("Q3", datetime.date(YEAR, 7, 1), datetime.date(YEAR, 9, 30), "Q3 · Jul–Set"),
        ("Q4", datetime.date(YEAR, 10, 1), datetime.date(YEAR, 12, 31), "Q4 · Out–Dez"),
    ]
    for q_code, q_start, q_end, q_label in quarters:
        qx = date_to_x(q_start)
        qw = ((q_end - q_start).days + 1) * PX_PER_DAY - 8
        card_nodes.append({
            "id": make_id(f"gantt:q:{q_code}"),
            "type": "text",
            "x": qx,
            "y": HEADER_Q_Y,
            "width": qw,
            "height": 56,
            "color": PALETTE["header"],
            "text": f"### {q_label}",
        })

    # 3. Month headers (Jan..Dez)
    for month in range(1, 13):
        days_in_m = calendar.monthrange(YEAR, month)[1]
        m_start = datetime.date(YEAR, month, 1)
        mx = date_to_x(m_start)
        mw = days_in_m * PX_PER_DAY - 8
        is_july = month == 7
        label = f"**{MONTH_NAMES_PT[month - 1]} 27** 🚀 Databricks" if is_july else f"**{MONTH_NAMES_PT[month - 1]} 27**"
        card_nodes.append({
            "id": make_id(f"gantt:m:{month:02d}"),
            "type": "text",
            "x": mx,
            "y": HEADER_M_Y,
            "width": mw,
            "height": 54,
            "color": PALETTE["milestone"] if is_july else PALETTE["month"],
            "text": label,
        })

    # 4. Pillar swimlanes with greedy sub-row packing (zero overlaps)
    cursor_y = 0

    for foco in focos:
        pilar = foco["pilar"]
        scheduled = [
            e for e in entregas
            if e["pilar"] == pilar
            and e["prioridade"] != "renuncia"
            and e["start_obj"] is not None
            and e["due_obj"] is not None
        ]
        scheduled.sort(key=lambda e: (e["start_obj"], e["due_obj"], e["basename"]))

        unscheduled_count = sum(
            1 for e in entregas
            if e["pilar"] == pilar
            and e["prioridade"] != "renuncia"
            and (e["start_obj"] is None or e["due_obj"] is None)
        )
        renuncia_count = sum(
            1 for e in entregas
            if e["pilar"] == pilar and e["prioridade"] == "renuncia"
        )

        # Pack cards into sub-rows without horizontal overlap
        subrow_end_x: list[int] = []
        placed_cards: list[tuple[int, int, int, dict]] = []  # (row_idx, x, w, item)

        for item in scheduled:
            x = date_to_x(item["start_obj"])
            dur_days = max(1, (item["due_obj"] - item["start_obj"]).days + 1)
            raw_w = dur_days * PX_PER_DAY
            w = max(MIN_CARD_W, raw_w)
            # Keep inside right boundary slightly extended if needed
            row_idx = None
            for idx, end_x in enumerate(subrow_end_x):
                if x >= end_x + 14:
                    row_idx = idx
                    subrow_end_x[idx] = x + w
                    break
            if row_idx is None:
                row_idx = len(subrow_end_x)
                subrow_end_x.append(x + w)
            placed_cards.append((row_idx, x, w, item))

        num_rows = max(1, len(subrow_end_x))
        inner_h = num_rows * CARD_H + (num_rows - 1) * SUBROW_GAP
        lane_h = max(160, inner_h + LANE_PAD_Y * 2)

        # Background swimlane group
        group_nodes.append({
            "id": make_id(f"gantt:group:{foco['basename']}"),
            "type": "group",
            "x": LABEL_X - 24,
            "y": cursor_y,
            "width": (TIMELINE_W - LABEL_X) + 80,
            "height": lane_h,
            "color": PALETTE["group"],
            "label": f"{foco['codigo']} — {pilar}",
        })

        # Left pillar anchor card
        meta_counts = f"📅 `{len(scheduled)}` agendados"
        if unscheduled_count:
            meta_counts += f" · ⏳ `{unscheduled_count}` sem data"
        if renuncia_count:
            meta_counts += f" · ⏸️ `{renuncia_count}` renúncias"

        card_nodes.append({
            "id": make_id(f"gantt:foco:{foco['basename']}"),
            "type": "text",
            "x": LABEL_X,
            "y": cursor_y + LANE_PAD_Y,
            "width": LABEL_W,
            "height": max(110, inner_h),
            "color": PALETTE["foco"],
            "text": f"**{foco['codigo']} · {pilar}**\n\n[[{foco['basename']}|{foco['display']}]]\n\n{meta_counts}",
        })

        if not placed_cards:
            card_nodes.append({
                "id": make_id(f"gantt:empty:{foco['basename']}"),
                "type": "text",
                "x": 20,
                "y": cursor_y + LANE_PAD_Y,
                "width": 520,
                "height": CARD_H,
                "color": PALETTE["group"],
                "text": (
                    f"*Nenhum item com data alocada ainda neste pilar.*\n"
                    f"Defina `startDate` e `dueDate` em [[00_Entregas_2027.base]] e rode `gerar_roadmap_gantt.py`."
                ),
            })
        else:
            for row_idx, x, w, item in placed_cards:
                y = cursor_y + LANE_PAD_Y + row_idx * (CARD_H + SUBROW_GAP)
                t_icon, _, t_color = TIPO_META.get(item["tipo"], ("🎯", "Entrega", PALETTE["entrega"]))
                s_icon, _ = STATUS_META.get(item["status"], ("📋", "Backlog"))
                sd_fmt = item["start_obj"].strftime("%d/%m")
                dd_fmt = item["due_obj"].strftime("%d/%m")
                weeks = round(((item["due_obj"] - item["start_obj"]).days + 1) / 7, 1)
                weeks_str = f"{int(weeks)}s" if weeks == int(weeks) else f"{weeks}s"
                prio = f" **{item['prioridade']}**" if item["prioridade"] else ""
                header = f"{t_icon}{prio} · {s_icon} · `{sd_fmt}→{dd_fmt}` ({weeks_str})"
                card_nodes.append({
                    "id": make_id(f"gantt:card:{item['basename']}"),
                    "type": "text",
                    "x": x,
                    "y": y,
                    "width": w,
                    "height": CARD_H,
                    "color": t_color,
                    "text": f"{header}\n[[{item['basename']}]]",
                })

        cursor_y += lane_h + LANE_GAP

    return {"nodes": group_nodes + card_nodes, "edges": []}


def validate_canvas(canvas: dict) -> tuple[int, int]:
    nodes = canvas["nodes"]
    ids = [n["id"] for n in nodes]
    assert len(ids) == len(set(ids)), "Duplicate Canvas IDs!"
    assert all(re.match(r"^[0-9a-f]{16}$", i) for i in ids), "Invalid Canvas ID format!"
    cards = [n for n in nodes if n["type"] != "group"]
    for i in range(len(cards)):
        a = cards[i]
        for j in range(i + 1, len(cards)):
            b = cards[j]
            if (
                a["x"] < b["x"] + b["width"]
                and a["x"] + a["width"] > b["x"]
                and a["y"] < b["y"] + b["height"]
                and a["y"] + a["height"] > b["y"]
            ):
                raise AssertionError(
                    f"Gantt Canvas overlap: {a['text'][:35]!r} vs {b['text'][:35]!r}"
                )
    return len(nodes), len(cards)


def build_standalone_html(data: dict) -> str:
    # Serialize clean JSON payload (excluding date objects)
    clean_entregas = []
    for e in data["entregas"]:
        dur_days = (
            (e["due_obj"] - e["start_obj"]).days + 1
            if e["start_obj"] and e["due_obj"]
            else 0
        )
        clean_entregas.append({
            "name": e["basename"],
            "pilar": e["pilar"],
            "trilha": e["trilha"],
            "tipo": e["tipo"],
            "prioridade": e["prioridade"],
            "status": e["status"],
            "quarter": e["quarter"],
            "startDate": e["startDate"],
            "dueDate": e["dueDate"],
            "days": dur_days,
            "resultado": e["resultado"],
            "kr": e["kr_codigo"],
            "objetivo": e["objetivo"],
            "summary": e["summary"],
            "checklist": e["checklist"],
        })

    payload = {
        "year": YEAR,
        "generatedAt": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "focos": data["focos"],
        "entregas": clean_entregas,
    }
    payload_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")

    return f"""<!DOCTYPE html>
<html lang="pt-BR" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>PDP 2027 — Roadmap Gantt Interativo</title>
  <style>
    :root {{
      --bg: #0f172a;
      --surface: #1e293b;
      --surface-2: #162033;
      --border: #334155;
      --grid: rgba(148, 163, 184, 0.14);
      --text: #f1f5f9;
      --text-muted: #94a3b8;
      --foco: #6366f1;
      --estudo: #8b5cf6;
      --certificacao: #ec4899;
      --entrega: #10b981;
      --milestone: #f59e0b;
      --today: #ef4444;
      --renuncia: #64748b;
      --shadow: 0 12px 32px rgba(0, 0, 0, 0.45);
    }}
    [data-theme="light"] {{
      --bg: #f8fafc;
      --surface: #ffffff;
      --surface-2: #f1f5f9;
      --border: #cbd5e1;
      --grid: rgba(100, 116, 139, 0.16);
      --text: #0f172a;
      --text-muted: #475569;
      --shadow: 0 12px 32px rgba(15, 23, 42, 0.12);
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.45;
    }}
    .wrap {{
      max-width: 1640px;
      margin: 0 auto;
      padding: 20px 24px 48px;
    }}
    header {{
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: flex-start;
      gap: 16px;
      margin-bottom: 18px;
    }}
    .title-block h1 {{
      margin: 0;
      font-size: 1.5rem;
      letter-spacing: -0.02em;
    }}
    .title-block p {{
      margin: 4px 0 0;
      color: var(--text-muted);
      font-size: 0.9rem;
    }}
    .header-actions {{
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
    }}
    button.btn {{
      background: var(--surface);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 7px 12px;
      font-size: 0.85rem;
      cursor: pointer;
      transition: border-color .15s, background .15s;
    }}
    button.btn:hover {{
      border-color: var(--foco);
    }}
    .kpis {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
      gap: 12px;
      margin-bottom: 16px;
    }}
    .kpi {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px 14px;
    }}
    .kpi .label {{
      font-size: 0.76rem;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }}
    .kpi .val {{
      font-size: 1.35rem;
      font-weight: 700;
      margin-top: 2px;
    }}
    .kpi .sub {{
      font-size: 0.78rem;
      color: var(--text-muted);
    }}
    .controls {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      align-items: center;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px 14px;
      margin-bottom: 16px;
    }}
    .controls select, .controls input[type="search"] {{
      background: var(--surface-2);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 7px;
      padding: 6px 10px;
      font-size: 0.85rem;
    }}
    .controls input[type="search"] {{ min-width: 220px; flex: 1; }}
    .legend {{
      display: flex;
      flex-wrap: wrap;
      gap: 14px;
      margin-left: auto;
      font-size: 0.82rem;
      color: var(--text-muted);
      align-items: center;
    }}
    .dot {{
      display: inline-block;
      width: 10px;
      height: 10px;
      border-radius: 3px;
      margin-right: 5px;
      vertical-align: middle;
    }}
    .gantt-shell {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      overflow-x: auto;
      position: relative;
    }}
    .gantt-grid {{
      min-width: 1120px;
    }}
    .gantt-row {{
      display: grid;
      grid-template-columns: 310px 1fr;
      border-bottom: 1px solid var(--grid);
    }}
    .gantt-row.header-q {{
      background: var(--surface-2);
      font-weight: 700;
      font-size: 0.8rem;
      color: var(--text-muted);
      border-bottom: 1px solid var(--border);
    }}
    .gantt-row.header-m {{
      background: var(--surface-2);
      font-weight: 600;
      font-size: 0.78rem;
      border-bottom: 1px solid var(--border);
    }}
    .cell-left {{
      padding: 9px 14px;
      border-right: 1px solid var(--border);
      display: flex;
      align-items: center;
      gap: 8px;
      position: sticky;
      left: 0;
      background: inherit;
      z-index: 3;
    }}
    .gantt-row.item-row {{
      background: var(--surface);
      transition: background .12s;
    }}
    .gantt-row.item-row:hover {{
      background: var(--surface-2);
    }}
    .gantt-row.group-row {{
      background: rgba(99, 102, 241, 0.12);
      font-weight: 700;
      font-size: 0.88rem;
      cursor: pointer;
    }}
    [data-theme="light"] .gantt-row.group-row {{
      background: rgba(99, 102, 241, 0.09);
    }}
    .group-row .cell-left {{
      background: transparent;
    }}
    .timeline-cols {{
      position: relative;
      display: flex;
      width: 100%;
    }}
    .q-col, .m-col {{
      text-align: center;
      padding: 6px 2px;
      border-right: 1px solid var(--grid);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }}
    .m-col.july {{
      color: var(--milestone);
      font-weight: 700;
    }}
    .timeline-track {{
      position: relative;
      height: 40px;
      background-image: linear-gradient(to right, var(--grid) 1px, transparent 1px);
      background-size: calc(100% / 12) 100%;
    }}
    .anchor-line {{
      position: absolute;
      top: 0;
      bottom: 0;
      width: 2px;
      background: rgba(245, 158, 11, 0.45);
      pointer-events: none;
      z-index: 1;
    }}
    .today-line {{
      position: absolute;
      top: 0;
      bottom: 0;
      width: 2px;
      background: var(--today);
      pointer-events: none;
      z-index: 2;
    }}
    .bar {{
      position: absolute;
      top: 6px;
      height: 28px;
      border-radius: 6px;
      color: #fff;
      font-size: 0.76rem;
      font-weight: 600;
      padding: 0 8px;
      display: flex;
      align-items: center;
      gap: 5px;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      cursor: pointer;
      z-index: 2;
      box-shadow: 0 2px 6px rgba(0, 0, 0, 0.25);
      transition: transform .1s, filter .1s;
    }}
    .bar:hover {{
      transform: translateY(-1px);
      filter: brightness(1.1);
    }}
    .bar.done {{ opacity: 0.72; }}
    .item-title {{
      font-size: 0.84rem;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      cursor: pointer;
    }}
    .badge {{
      font-size: 0.7rem;
      padding: 2px 6px;
      border-radius: 999px;
      background: var(--surface-2);
      border: 1px solid var(--border);
      color: var(--text-muted);
      white-space: nowrap;
    }}
    .badge.p0 {{ border-color: var(--milestone); color: var(--milestone); }}
    .badge.renuncia {{ border-color: var(--renuncia); color: var(--renuncia); }}
    .tooltip {{
      position: fixed;
      z-index: 50;
      pointer-events: none;
      background: var(--surface);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 10px 12px;
      max-width: 340px;
      box-shadow: var(--shadow);
      font-size: 0.8rem;
      display: none;
    }}
    .tooltip .tt-title {{ font-weight: 700; margin-bottom: 4px; font-size: 0.86rem; }}
    .tooltip .tt-meta {{ color: var(--text-muted); margin-bottom: 4px; }}
    .drawer-backdrop {{
      position: fixed;
      inset: 0;
      background: rgba(0, 0, 0, 0.5);
      z-index: 60;
      display: none;
      justify-content: flex-end;
    }}
    .drawer-backdrop.open {{ display: flex; }}
    .drawer {{
      width: min(480px, 94vw);
      background: var(--surface);
      height: 100%;
      padding: 22px;
      overflow-y: auto;
      border-left: 1px solid var(--border);
      box-shadow: var(--shadow);
    }}
    .drawer h2 {{ margin: 0 0 8px; font-size: 1.15rem; }}
    .drawer .kv {{ display: grid; grid-template-columns: 110px 1fr; gap: 6px 10px; font-size: 0.85rem; margin: 14px 0; }}
    .drawer .kv .k {{ color: var(--text-muted); }}
    .drawer ul {{ padding-left: 18px; font-size: 0.86rem; }}
    .extra-section {{
      margin-top: 22px;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px;
    }}
    .extra-section h3 {{ margin: 0 0 10px; font-size: 1rem; }}
    table.extra {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.84rem;
    }}
    table.extra th, table.extra td {{
      text-align: left;
      padding: 8px 10px;
      border-bottom: 1px solid var(--grid);
    }}
    table.extra th {{ color: var(--text-muted); font-weight: 600; font-size: 0.78rem; text-transform: uppercase; }}
    .empty-msg {{
      padding: 28px;
      text-align: center;
      color: var(--text-muted);
    }}
    @media print {{
      @page {{ size: landscape; margin: 10mm; }}
      :root, [data-theme="dark"] {{
        --bg: #ffffff; --surface: #ffffff; --surface-2: #f8fafc;
        --border: #cbd5e1; --text: #0f172a; --text-muted: #475569;
      }}
      .header-actions, .controls {{ display: none !important; }}
      .wrap {{ padding: 0; max-width: none; }}
      .gantt-shell {{ overflow: visible; }}
    }}
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <div class="title-block">
        <h1>PDP 2027 — Roadmap Gantt</h1>
        <p id="subtitle">ML Engineering Manager · Daily Banking</p>
      </div>
      <div class="header-actions">
        <button class="btn" id="toggleExtra">Mostrar sem data / renúncias</button>
        <button class="btn" id="toggleTheme">Alternar Tema</button>
        <button class="btn" onclick="window.print()">Imprimir / PDF</button>
      </div>
    </header>

    <section class="kpis" id="kpis"></section>

    <section class="controls">
      <select id="filterPilar"><option value="">Todos os Pilares</option></select>
      <select id="filterTipo">
        <option value="">Todos os Tipos</option>
        <option value="estudo">📚 Estudos</option>
        <option value="certificacao">🏅 Certificações</option>
        <option value="entrega">🎯 Entregas</option>
      </select>
      <select id="filterStatus">
        <option value="">Todos os Status</option>
        <option value="backlog">📋 Backlog</option>
        <option value="in-progress">🔄 Em andamento</option>
        <option value="done">✅ Concluído</option>
      </select>
      <input type="search" id="searchBox" placeholder="Buscar por título, trilha ou KR..." />
      <div class="legend">
        <span><i class="dot" style="background:var(--estudo)"></i>Estudo</span>
        <span><i class="dot" style="background:var(--certificacao)"></i>Certificação</span>
        <span><i class="dot" style="background:var(--entrega)"></i>Entrega</span>
        <span><i class="dot" style="background:var(--milestone)"></i>Jul/27 Databricks</span>
      </div>
    </section>

    <div class="gantt-shell">
      <div class="gantt-grid" id="gantt"></div>
    </div>

    <div id="extraContainer" style="display:none"></div>
  </div>

  <div class="tooltip" id="tooltip"></div>
  <div class="drawer-backdrop" id="drawerBackdrop">
    <div class="drawer" id="drawer"></div>
  </div>

  <script>
    const DATA = {payload_json};
    const YEAR = DATA.year;
    const YEAR_START = new Date(YEAR + "-01-01T00:00:00");
    const YEAR_END = new Date(YEAR + "-12-31T00:00:00");
    const TOTAL_DAYS = Math.round((YEAR_END - YEAR_START) / 86400000) + 1;
    const MONTHS = ["Jan","Fev","Mar","Abr","Mai","Jun","Jul","Ago","Set","Out","Nov","Dez"];
    const COLORS = {{ estudo: "var(--estudo)", certificacao: "var(--certificacao)", entrega: "var(--entrega)" }};
    const ICONS = {{ estudo: "📚", certificacao: "🏅", entrega: "🎯" }};
    const STATUS_LABEL = {{ "backlog": "📋 Backlog", "in-progress": "🔄 Em andamento", "done": "✅ Concluído", "dropped": "⛔ Cancelado" }};

    let showExtra = false;
    const collapsed = new Set();

    // Theme init
    const savedTheme = localStorage.getItem("pdp2027-theme");
    if (savedTheme) document.documentElement.setAttribute("data-theme", savedTheme);
    document.getElementById("toggleTheme").addEventListener("click", () => {{
      const cur = document.documentElement.getAttribute("data-theme");
      const next = cur === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      localStorage.setItem("pdp2027-theme", next);
    }});

    document.getElementById("subtitle").textContent =
      `ML Engineering Manager · Daily Banking · Atualizado em ${{DATA.generatedAt}}`;

    // Populate pilar dropdown
    const pilarSel = document.getElementById("filterPilar");
    DATA.focos.forEach(f => {{
      const opt = document.createElement("option");
      opt.value = f.pilar;
      opt.textContent = `${{f.codigo}} · ${{f.pilar}}`;
      pilarSel.appendChild(opt);
    }});

    function dayOffset(iso) {{
      const d = new Date(iso + "T00:00:00");
      return Math.max(0, Math.min(TOTAL_DAYS - 1, Math.round((d - YEAR_START) / 86400000)));
    }}

    function fmtDate(iso) {{
      if (!iso) return "—";
      const [y, m, d] = iso.split("-");
      return `${{d}}/${{m}}/${{y}}`;
    }}

    function esc(s) {{
      return String(s || "").replace(/[&<>"']/g, c => ({{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;","'":"&#39;"}}[c]));
    }}

    function getFiltered() {{
      const p = pilarSel.value;
      const t = document.getElementById("filterTipo").value;
      const st = document.getElementById("filterStatus").value;
      const q = document.getElementById("searchBox").value.trim().toLowerCase();
      return DATA.entregas.filter(e => {{
        if (p && e.pilar !== p) return false;
        if (t && e.tipo !== t) return false;
        if (st && e.status !== st) return false;
        if (q) {{
          const hay = (e.name + " " + e.trilha + " " + e.kr + " " + e.resultado + " " + e.pilar).toLowerCase();
          if (!hay.includes(q)) return false;
        }}
        return true;
      }});
    }}

    function renderKPIs(items) {{
      const scheduled = items.filter(e => e.startDate && e.dueDate && e.prioridade !== "renuncia");
      const unscheduled = items.filter(e => (!e.startDate || !e.dueDate) && e.prioridade !== "renuncia");
      const renuncias = items.filter(e => e.prioridade === "renuncia");
      const done = scheduled.filter(e => e.status === "done").length;
      const inProg = scheduled.filter(e => e.status === "in-progress").length;
      const totalWeeks = Math.round(scheduled.reduce((acc, e) => acc + e.days, 0) / 7);

      document.getElementById("kpis").innerHTML = `
        <div class="kpi"><div class="label">Agendados no Gantt</div><div class="val">${{scheduled.length}}</div><div class="sub">~${{totalWeeks}} semanas alocadas</div></div>
        <div class="kpi"><div class="label">Em Andamento / Concluídos</div><div class="val">${{inProg}} / ${{done}}</div><div class="sub">de ${{scheduled.length}} agendados</div></div>
        <div class="kpi"><div class="label">Aguardando Data</div><div class="val">${{unscheduled.length}}</div><div class="sub">entregas práticas a agendar</div></div>
        <div class="kpi"><div class="label">Renúncias Conscientes</div><div class="val">${{renuncias.length}}</div><div class="sub">mantidas em backlog</div></div>
      `;
    }}

    function renderGantt() {{
      const items = getFiltered();
      renderKPIs(items);
      const scheduled = items.filter(e => e.startDate && e.dueDate && e.prioridade !== "renuncia");

      const julyPct = (dayOffset(`${{YEAR}}-07-01`) / TOTAL_DAYS) * 100;
      const now = new Date();
      let todayPct = null;
      if (now.getFullYear() === YEAR) {{
        const isoToday = now.toISOString().slice(0, 10);
        todayPct = (dayOffset(isoToday) / TOTAL_DAYS) * 100;
      }}

      // Quarter proportions
      const qBounds = [
        ["Q1 · Jan–Mar", `${{YEAR}}-01-01`, `${{YEAR}}-03-31`],
        ["Q2 · Abr–Jun", `${{YEAR}}-04-01`, `${{YEAR}}-06-30`],
        ["Q3 · Jul–Set", `${{YEAR}}-07-01`, `${{YEAR}}-09-30`],
        ["Q4 · Out–Dez", `${{YEAR}}-10-01`, `${{YEAR}}-12-31`],
      ];
      const qHtml = qBounds.map(([lbl, s, e]) => {{
        const w = ((dayOffset(e) - dayOffset(s) + 1) / TOTAL_DAYS) * 100;
        return `<div class="q-col" style="width:${{w}}%">${{lbl}}</div>`;
      }}).join("");

      const mHtml = MONTHS.map((m, idx) => {{
        const days = new Date(YEAR, idx + 1, 0).getDate();
        const w = (days / TOTAL_DAYS) * 100;
        const cls = idx === 6 ? "m-col july" : "m-col";
        const lbl = idx === 6 ? `${{m}} 🚀` : m;
        return `<div class="${{cls}}" style="width:${{w}}%">${{lbl}}</div>`;
      }}).join("");

      let htmlOut = `
        <div class="gantt-row header-q">
          <div class="cell-left">Pilar / Entregável</div>
          <div class="timeline-cols">${{qHtml}}</div>
        </div>
        <div class="gantt-row header-m">
          <div class="cell-left">Trilha & Status</div>
          <div class="timeline-cols">${{mHtml}}</div>
        </div>
      `;

      let renderedAny = false;
      DATA.focos.forEach(foco => {{
        const laneItems = scheduled
          .filter(e => e.pilar === foco.pilar)
          .sort((a, b) => a.startDate.localeCompare(b.startDate) || a.name.localeCompare(b.name));
        if (!laneItems.length) return;
        renderedAny = true;
        const isCollapsed = collapsed.has(foco.pilar);
        const arrow = isCollapsed ? "▸" : "▾";
        htmlOut += `
          <div class="gantt-row group-row" data-pilar="${{esc(foco.pilar)}}">
            <div class="cell-left">${{arrow}} ${{esc(foco.codigo)}} · ${{esc(foco.pilar)}} <span class="badge">${{laneItems.length}}</span></div>
            <div class="timeline-track" style="height:36px">
              <div class="anchor-line" style="left:${{julyPct}}%"></div>
              ${{todayPct !== null ? `<div class="today-line" style="left:${{todayPct}}%"></div>` : ""}}
            </div>
          </div>
        `;
        if (!isCollapsed) {{
          laneItems.forEach(item => {{
            const leftPct = (dayOffset(item.startDate) / TOTAL_DAYS) * 100;
            const widthPct = Math.max(2.2, (item.days / TOTAL_DAYS) * 100);
            const color = COLORS[item.tipo] || "var(--entrega)";
            const icon = ICONS[item.tipo] || "🎯";
            const weeks = (item.days / 7).toFixed(1).replace(/\\.0$/, "");
            const idx = DATA.entregas.indexOf(item);
            htmlOut += `
              <div class="gantt-row item-row">
                <div class="cell-left" data-idx="${{idx}}">
                  <span>${{icon}}</span>
                  <span class="item-title" title="${{esc(item.name)}}">${{esc(item.name)}}</span>
                  ${{item.prioridade === "P0" ? '<span class="badge p0">P0</span>' : ""}}
                </div>
                <div class="timeline-track">
                  <div class="anchor-line" style="left:${{julyPct}}%"></div>
                  ${{todayPct !== null ? `<div class="today-line" style="left:${{todayPct}}%"></div>` : ""}}
                  <div class="bar ${{item.status === "done" ? "done" : ""}}"
                       data-idx="${{idx}}"
                       style="left:${{leftPct}}%;width:${{widthPct}}%;background:${{color}}">
                    ${{esc(item.quarter || "")}} · ${{weeks}}s
                  </div>
                </div>
              </div>
            `;
          }});
        }}
      }});

      if (!renderedAny) {{
        htmlOut += `<div class="empty-msg">Nenhum item agendado corresponde aos filtros atuais.</div>`;
      }}

      const ganttEl = document.getElementById("gantt");
      ganttEl.innerHTML = htmlOut;

      ganttEl.querySelectorAll(".group-row").forEach(row => {{
        row.addEventListener("click", () => {{
          const p = row.getAttribute("data-pilar");
          if (collapsed.has(p)) collapsed.delete(p); else collapsed.add(p);
          renderGantt();
        }});
      }});

      const tooltip = document.getElementById("tooltip");
      ganttEl.querySelectorAll(".bar, .item-row .cell-left").forEach(el => {{
        const idx = Number(el.getAttribute("data-idx"));
        const item = DATA.entregas[idx];
        el.addEventListener("click", () => openDrawer(item));
        if (el.classList.contains("bar")) {{
          el.addEventListener("mouseenter", ev => {{
            const weeks = (item.days / 7).toFixed(1).replace(/\\.0$/, "");
            tooltip.innerHTML = `
              <div class="tt-title">${{ICONS[item.tipo] || "🎯"}} ${{esc(item.name)}}</div>
              <div class="tt-meta">${{esc(item.pilar)}} · ${{esc(item.trilha)}}</div>
              <div class="tt-meta">📅 ${{fmtDate(item.startDate)}} → ${{fmtDate(item.dueDate)}} (${{weeks}} sem · ${{esc(item.quarter)}})</div>
              <div class="tt-meta">${{STATUS_LABEL[item.status] || item.status}} · ${{esc(item.kr)}}</div>
            `;
            tooltip.style.display = "block";
            moveTooltip(ev);
          }});
          el.addEventListener("mousemove", moveTooltip);
          el.addEventListener("mouseleave", () => {{ tooltip.style.display = "none"; }});
        }}
      }});

      renderExtra(items);
    }}

    function moveTooltip(ev) {{
      const tt = document.getElementById("tooltip");
      const x = Math.min(window.innerWidth - 360, ev.clientX + 14);
      const y = Math.min(window.innerHeight - 160, ev.clientY + 14);
      tt.style.left = x + "px";
      tt.style.top = y + "px";
    }}

    function openDrawer(item) {{
      const weeks = item.days ? `${{(item.days / 7).toFixed(1).replace(/\\.0$/, "")}} semanas` : "Sem data";
      const checklistHtml = item.checklist && item.checklist.length
        ? `<h4>Definição de Pronto / Checklist</h4><ul>${{item.checklist.map(c => `<li>${{c.done ? "✅" : "⬜"}} ${{esc(c.text)}}</li>`).join("")}}</ul>`
        : "";
      const summaryHtml = item.summary ? `<p style="font-size:0.88rem;color:var(--text-muted)">${{esc(item.summary)}}</p>` : "";
      document.getElementById("drawer").innerHTML = `
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px">
          <span class="badge">${{ICONS[item.tipo] || "🎯"}} ${{esc(item.tipo)}}</span>
          <button class="btn" onclick="closeDrawer()">Fechar ✕</button>
        </div>
        <h2>${{esc(item.name)}}</h2>
        ${{summaryHtml}}
        <div class="kv">
          <div class="k">Pilar</div><div>${{esc(item.pilar)}}</div>
          <div class="k">Trilha</div><div>${{esc(item.trilha)}}</div>
          <div class="k">KR</div><div><strong>${{esc(item.kr)}}</strong> — ${{esc(item.resultado)}}</div>
          <div class="k">Objetivo</div><div>${{esc(item.objetivo)}}</div>
          <div class="k">Prioridade</div><div>${{esc(item.prioridade || "—")}}</div>
          <div class="k">Status</div><div>${{STATUS_LABEL[item.status] || item.status}}</div>
          <div class="k">Janela</div><div>${{fmtDate(item.startDate)}} → ${{fmtDate(item.dueDate)}} (${{weeks}})</div>
        </div>
        ${{checklistHtml}}
      `;
      document.getElementById("drawerBackdrop").classList.add("open");
    }}

    function closeDrawer() {{
      document.getElementById("drawerBackdrop").classList.remove("open");
    }}
    document.getElementById("drawerBackdrop").addEventListener("click", ev => {{
      if (ev.target.id === "drawerBackdrop") closeDrawer();
    }});
    document.addEventListener("keydown", ev => {{ if (ev.key === "Escape") closeDrawer(); }});

    function renderExtra(items) {{
      const container = document.getElementById("extraContainer");
      if (!showExtra) {{ container.style.display = "none"; return; }}
      container.style.display = "block";
      const unscheduled = items.filter(e => (!e.startDate || !e.dueDate) && e.prioridade !== "renuncia");
      const renuncias = items.filter(e => e.prioridade === "renuncia");

      const makeTable = (rows) => rows.length ? `
        <table class="extra">
          <thead><tr><th>Item</th><th>Pilar</th><th>Trilha</th><th>Tipo</th><th>Status</th></tr></thead>
          <tbody>${{rows.map(e => {{
            const idx = DATA.entregas.indexOf(e);
            return `<tr style="cursor:pointer" onclick="openDrawer(DATA.entregas[${{idx}}])">
              <td>${{ICONS[e.tipo] || "🎯"}} ${{esc(e.name)}}</td>
              <td>${{esc(e.pilar)}}</td>
              <td>${{esc(e.trilha)}}</td>
              <td>${{esc(e.tipo)}}</td>
              <td>${{STATUS_LABEL[e.status] || e.status}}</td>
            </tr>`;
          }}).join("")}}</tbody>
        </table>` : `<p style="color:var(--text-muted);font-size:0.86rem">Nenhum item nesta categoria.</p>`;

      container.innerHTML = `
        <section class="extra-section">
          <h3>⏳ Aguardando alocação de data (${{unscheduled.length}})</h3>
          ${{makeTable(unscheduled)}}
        </section>
        <section class="extra-section">
          <h3>⏸️ Renúncias conscientes em backlog (${{renuncias.length}})</h3>
          ${{makeTable(renuncias)}}
        </section>
      `;
    }}

    document.getElementById("toggleExtra").addEventListener("click", ev => {{
      showExtra = !showExtra;
      ev.target.textContent = showExtra ? "Ocultar sem data / renúncias" : "Mostrar sem data / renúncias";
      renderExtra(getFiltered());
    }});

    ["filterPilar", "filterTipo", "filterStatus"].forEach(id =>
      document.getElementById(id).addEventListener("change", renderGantt)
    );
    document.getElementById("searchBox").addEventListener("input", renderGantt);

    renderGantt();
  </script>
</body>
</html>
"""


def main() -> None:
    data = load_vault_data()

    # 1. Generate & validate Canvas Gantt
    canvas = build_gantt_canvas(data)
    node_count, card_count = validate_canvas(canvas)
    OUTPUT_CANVAS.write_text(
        json.dumps(canvas, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    # 2. Generate Standalone Interactive HTML Gantt
    OUTPUT_HTML.parent.mkdir(parents=True, exist_ok=True)
    html_content = build_standalone_html(data)
    OUTPUT_HTML.write_text(html_content, encoding="utf-8")

    scheduled_cnt = sum(
        1 for e in data["entregas"]
        if e["start_obj"] and e["due_obj"] and e["prioridade"] != "renuncia"
    )
    print(
        f"Gantt Canvas OK: {OUTPUT_CANVAS.name} ({node_count} nodes, {card_count} cards, 0 overlaps) | "
        f"HTML OK: {OUTPUT_HTML.relative_to(ROOT).as_posix()} ({len(html_content):,} bytes, {scheduled_cnt} scheduled items)"
    )


if __name__ == "__main__":
    main()
