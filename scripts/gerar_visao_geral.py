"""Gera o mapa visual nativo do Obsidian (00_Visao_Geral_PDP_2027.canvas)
a partir da hierarquia real do vault:
  010_foco -> 020_objetivo -> 030_resultado -> 040_entrega

Uso:
  python scripts/gerar_visao_geral.py
"""

import hashlib
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT_CANVAS = ROOT / "00_Visao_Geral_PDP_2027.canvas"

# Layout constants (aligned to 20px grid)
COL_X = {
    "foco": 0,
    "objetivo": 460,
    "resultado": 940,
    "entrega": 1460,
}
COL_W = {
    "foco": 340,
    "objetivo": 360,
    "resultado": 400,
    "entrega": 440,
}
CARD_H = {
    "foco": 140,
    "objetivo": 120,
    "resultado": 130,
    "entrega": 90,
}
GAP_ENT = 20
GAP_RES = 40
GAP_OBJ = 60
GAP_FOCO = 120
GROUP_PAD = 40

# Dual-theme palette (refined jewel tones + neutral slate, balanced for Dark & Light themes)
PALETTE = {
    "group": "#64748B",        # Slate 500 — neutral frame
    "header": "#475569",       # Slate 600 — understated column banner
    "edge": "#64748B",         # Slate 500 — clean connectors without visual noise
    "foco": "#6366F1",         # Indigo 500 — strategic pillar (root)
    "objetivo": "#0EA5E9",     # Sky 500 — objectives
    "resultado": "#D97706",    # Amber 600 — measurable KRs
    "entrega": "#10B981",      # Emerald 500 — practical deliverables
    "estudo": "#8B5CF6",       # Violet 500 — studies & books
    "certificacao": "#EC4899", # Pink 500 — certifications
}

STATUS_BADGE = {
    "done": "✅ done",
    "in-progress": "🔄 in-progress",
    "dropped": "⛔ dropped",
    "backlog": "📋 backlog",
}

TIPO_STYLE = {
    "estudo": ("📚", PALETTE["estudo"]),
    "certificacao": ("🏅", PALETTE["certificacao"]),
    "entrega": ("🎯", PALETTE["entrega"]),
}


def make_id(seed: str) -> str:
    return hashlib.sha256(seed.encode("utf-8")).hexdigest()[:16]


def parse_frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
    if not m:
        return {}
    fm: dict = {}
    current_key = None
    for raw_line in m.group(1).splitlines():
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
    return fm


def extract_link_target(value) -> str:
    if not value:
        return ""
    raw = value[0] if isinstance(value, list) else str(value)
    m = re.search(r"\[\[([^\]|#]+)", raw)
    return m.group(1).strip() if m else ""


def load_folder(folder_name: str) -> list[dict]:
    folder = ROOT / folder_name
    if not folder.exists():
        return []
    items = []
    for p in sorted(folder.glob("*.md")):
        fm = parse_frontmatter(p)
        items.append({"basename": p.stem, "path": p.relative_to(ROOT).as_posix(), "fm": fm})
    return items


def build_canvas() -> dict:
    focos = load_folder("010_foco")
    objetivos = load_folder("020_objetivo")
    resultados = load_folder("030_resultado")
    entregas = load_folder("040_entrega")

    # Sort focos, objetivos, resultados by codigo (fallback basename)
    focos.sort(key=lambda x: (x["fm"].get("codigo") or "", x["basename"]))
    objetivos.sort(key=lambda x: (x["fm"].get("codigo") or "", x["basename"]))
    resultados.sort(key=lambda x: (x["fm"].get("codigo") or "", x["basename"]))
    entregas.sort(key=lambda x: (x["fm"].get("startDate") or "9999-99-99", x["basename"]))

    obj_by_foco: dict[str, list[dict]] = {f["basename"]: [] for f in focos}
    for o in objetivos:
        parent = extract_link_target(o["fm"].get("foco"))
        if parent in obj_by_foco:
            obj_by_foco[parent].append(o)

    res_by_obj: dict[str, list[dict]] = {o["basename"]: [] for o in objetivos}
    for r in resultados:
        parent = extract_link_target(r["fm"].get("objetivo"))
        if parent in res_by_obj:
            res_by_obj[parent].append(r)

    ent_by_res: dict[str, list[dict]] = {r["basename"]: [] for r in resultados}
    for e in entregas:
        parent = extract_link_target(e["fm"].get("resultado"))
        if parent in ent_by_res:
            ent_by_res[parent].append(e)

    group_nodes = []
    card_nodes = []
    edges = []

    # Column header banners (neutral slate so cards stay the visual focus)
    headers = [
        ("hdr_foco", "foco", "### 1. Áreas de Foco"),
        ("hdr_obj", "objetivo", "### 2. Objetivos"),
        ("hdr_res", "resultado", "### 3. Resultados-Chave (KRs)"),
        ("hdr_ent", "entrega", "### 4. Entregáveis"),
    ]
    for key, col, label in headers:
        card_nodes.append({
            "id": make_id(key),
            "type": "text",
            "x": COL_X[col],
            "y": -140,
            "width": COL_W[col],
            "height": 70,
            "color": PALETTE["header"],
            "text": label,
        })

    cursor_y = 0

    for foco in focos:
        foco_top = cursor_y
        foco_objs = obj_by_foco.get(foco["basename"], [])

        obj_entries = []
        obj_y = cursor_y

        for obj in foco_objs:
            obj_top = obj_y
            obj_res_list = res_by_obj.get(obj["basename"], [])
            res_entries = []
            res_y = obj_y

            for res in obj_res_list:
                res_top = res_y
                res_ents = ent_by_res.get(res["basename"], [])
                ent_entries = []
                ent_y = res_y

                for ent in res_ents:
                    ent_id = make_id(f"node:entrega:{ent['basename']}")
                    tipo = ent["fm"].get("tipo") or "entrega"
                    prioridade = ent["fm"].get("prioridade") or ""
                    icon, ent_color = TIPO_STYLE.get(tipo, ("🎯", PALETTE["entrega"]))
                    status = ent["fm"].get("status") or "backlog"
                    status_str = STATUS_BADGE.get(status, status)
                    quarter = ent["fm"].get("quarter")
                    start_dt = ent["fm"].get("startDate")
                    due_dt = ent["fm"].get("dueDate")

                    if prioridade == "renuncia":
                        ent_color = PALETTE["group"]
                        meta_line = f"⏸️ `renúncia` · {icon} `{tipo}` · {status_str}"
                    else:
                        meta_line = f"{icon} `{tipo}`"
                        if prioridade:
                            meta_line += f" · **{prioridade}**"
                        meta_line += f" · {status_str}"
                        if quarter:
                            meta_line += f" · **{quarter}**"
                        if start_dt and due_dt:
                            meta_line += f" ({start_dt[5:]}→{due_dt[5:]})"

                    ent_entries.append({
                        "id": ent_id,
                        "type": "text",
                        "x": COL_X["entrega"],
                        "y": ent_y,
                        "width": COL_W["entrega"],
                        "height": CARD_H["entrega"],
                        "color": ent_color,
                        "text": f"{meta_line}\n[[{ent['basename']}]]",
                    })
                    ent_y += CARD_H["entrega"] + GAP_ENT

                if ent_entries:
                    ent_block_h = (ent_y - GAP_ENT) - res_top
                else:
                    ent_block_h = CARD_H["resultado"]

                res_block_h = max(CARD_H["resultado"], ent_block_h)
                res_card_y = res_top + (res_block_h - CARD_H["resultado"]) // 2

                res_id = make_id(f"node:resultado:{res['basename']}")
                codigo = res["fm"].get("codigo") or "KR"
                atual = res["fm"].get("atual") or "0"
                meta = res["fm"].get("meta") or "?"
                unidade = res["fm"].get("unidade") or ""
                metric_str = f"`{atual} / {meta} {unidade}`".strip()

                res_entries.append({
                    "node": {
                        "id": res_id,
                        "type": "text",
                        "x": COL_X["resultado"],
                        "y": res_card_y,
                        "width": COL_W["resultado"],
                        "height": CARD_H["resultado"],
                        "color": PALETTE["resultado"],
                        "text": f"**{codigo}** · {metric_str}\n\n[[{res['basename']}]]",
                    },
                    "ents": ent_entries,
                })

                for ent_node in ent_entries:
                    edges.append({
                        "id": make_id(f"edge:{res_id}->{ent_node['id']}"),
                        "fromNode": res_id,
                        "fromSide": "right",
                        "toNode": ent_node["id"],
                        "toSide": "left",
                        "toEnd": "arrow",
                        "color": PALETTE["edge"],
                    })

                res_y = res_top + res_block_h + GAP_RES

            if res_entries:
                obj_block_h = (res_y - GAP_RES) - obj_top
            else:
                obj_block_h = CARD_H["objetivo"]

            obj_block_h = max(CARD_H["objetivo"], obj_block_h)
            obj_card_y = obj_top + (obj_block_h - CARD_H["objetivo"]) // 2

            obj_id = make_id(f"node:objetivo:{obj['basename']}")
            obj_code = obj["fm"].get("codigo") or "OBJ"

            obj_entries.append({
                "node": {
                    "id": obj_id,
                    "type": "text",
                    "x": COL_X["objetivo"],
                    "y": obj_card_y,
                    "width": COL_W["objetivo"],
                    "height": CARD_H["objetivo"],
                    "color": PALETTE["objetivo"],
                    "text": f"**{obj_code}**\n\n[[{obj['basename']}]]",
                },
                "res": res_entries,
            })

            for res_entry in res_entries:
                edges.append({
                    "id": make_id(f"edge:{obj_id}->{res_entry['node']['id']}"),
                    "fromNode": obj_id,
                    "fromSide": "right",
                    "toNode": res_entry["node"]["id"],
                    "toSide": "left",
                    "toEnd": "arrow",
                    "color": PALETTE["edge"],
                })

            obj_y = obj_top + obj_block_h + GAP_OBJ

        if obj_entries:
            foco_block_h = (obj_y - GAP_OBJ) - foco_top
        else:
            foco_block_h = CARD_H["foco"]

        foco_block_h = max(CARD_H["foco"], foco_block_h)
        foco_card_y = foco_top + (foco_block_h - CARD_H["foco"]) // 2

        foco_id = make_id(f"node:foco:{foco['basename']}")
        foco_code = foco["fm"].get("codigo") or "F"
        foco_pilar = foco["fm"].get("pilar") or foco["basename"]
        display_name = re.sub(r"^\d+\.\d+_", "", foco["basename"])

        # Background swimlane group for this Foco
        group_nodes.append({
            "id": make_id(f"group:foco:{foco['basename']}"),
            "type": "group",
            "x": COL_X["foco"] - GROUP_PAD,
            "y": foco_top - GROUP_PAD,
            "width": (COL_X["entrega"] + COL_W["entrega"] - COL_X["foco"]) + (GROUP_PAD * 2),
            "height": foco_block_h + (GROUP_PAD * 2),
            "color": PALETTE["group"],
            "label": f"{foco_code} — {foco_pilar}",
        })

        card_nodes.append({
            "id": foco_id,
            "type": "text",
            "x": COL_X["foco"],
            "y": foco_card_y,
            "width": COL_W["foco"],
            "height": CARD_H["foco"],
            "color": PALETTE["foco"],
            "text": f"**{foco_code} · {foco_pilar}**\n\n[[{foco['basename']}|{display_name}]]",
        })

        for obj_entry in obj_entries:
            card_nodes.append(obj_entry["node"])
            edges.append({
                "id": make_id(f"edge:{foco_id}->{obj_entry['node']['id']}"),
                "fromNode": foco_id,
                "fromSide": "right",
                "toNode": obj_entry["node"]["id"],
                "toSide": "left",
                "toEnd": "arrow",
                "color": PALETTE["edge"],
            })
            for res_entry in obj_entry["res"]:
                card_nodes.append(res_entry["node"])
                for ent_node in res_entry["ents"]:
                    card_nodes.append(ent_node)

        cursor_y = foco_top + foco_block_h + GAP_FOCO

    return {"nodes": group_nodes + card_nodes, "edges": edges}


def validate_vault(canvas: dict) -> None:
    errors: list[str] = []

    # 1. Validate .obsidian JSON files
    obs_dir = ROOT / ".obsidian"
    if obs_dir.exists():
        for p in sorted(obs_dir.glob("*.json")):
            try:
                json.loads(p.read_text(encoding="utf-8"))
            except Exception as exc:
                errors.append(f"Invalid JSON in {p.name}: {exc}")

    # 2. Index all vault notes/files and check wikilinks
    all_files: dict[str, Path] = {}
    for p in ROOT.rglob("*"):
        if any(part in (".git", ".obsidian") for part in p.parts):
            continue
        if p.is_file():
            all_files[p.name] = p
            if p.suffix == ".md":
                all_files[p.stem] = p

    md_count = 0
    link_count = 0
    for p in sorted(ROOT.rglob("*.md")):
        if any(part in (".git", ".obsidian", "099_templates") for part in p.parts):
            continue
        md_count += 1
        rel = p.relative_to(ROOT).as_posix()
        txt = p.read_text(encoding="utf-8")
        for lm in re.finditer(r"!?\[\[([^\]|#]+)", txt):
            target = lm.group(1).strip()
            if not target:
                continue
            link_count += 1
            if target not in all_files:
                errors.append(f"Broken wikilink in {rel}: [[{target}]]")

    # 3. Validate Canvas IDs, edges, and card overlaps
    nodes = canvas["nodes"]
    edges = canvas["edges"]
    node_ids = [n["id"] for n in nodes]
    edge_ids = [e["id"] for e in edges]
    all_ids = node_ids + edge_ids
    if len(all_ids) != len(set(all_ids)):
        errors.append("Duplicate IDs found in canvas!")
    node_id_set = set(node_ids)
    for e in edges:
        if e["fromNode"] not in node_id_set:
            errors.append(f"Missing fromNode: {e['fromNode']}")
        if e["toNode"] not in node_id_set:
            errors.append(f"Missing toNode: {e['toNode']}")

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
                errors.append(f"Canvas overlap: {a['id']} vs {b['id']}")

    if errors:
        for err in errors:
            print("ERROR:", err)
        raise SystemExit(1)

    print(
        f"Vault OK: {md_count} md files, {link_count} wikilinks | "
        f"Canvas OK: {len(nodes)} nodes ({len(cards)} cards), {len(edges)} edges, 0 overlaps."
    )


def main() -> None:
    canvas = build_canvas()
    OUTPUT_CANVAS.write_text(
        json.dumps(canvas, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    validate_vault(canvas)


if __name__ == "__main__":
    main()
