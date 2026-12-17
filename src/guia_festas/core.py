"""Core of ARA 1366: score festivals and fit a route into your days.

Pure functions over festivals you list; demo towns/stories are fictional.
Score = appeal*6 (0..60) + interest match (12 each, max 24)
      + season fit (same month 16, adjacent month 8, else 0).
"""

DEMO_FESTIVALS = [{'name': 'São João do Vale', 'city': 'Vale do Milho', 'region': 'Nordeste', 'month': 6, 'day': 23, 'duration_days': 3, 'tags': ['music', 'food', 'dance'], 'appeal': 9, 'cost': 420, 'story': {'en': 'Bonfires light the square and quadrilha dancers trade verses until dawn.', 'pt': 'Fogueiras acendem a praça e as quadrilhas trocam versos até o amanhecer.', 'es': 'Las hogueras iluminan la plaza y las cuadrillas intercambian versos hasta el amanecer.'}}, {'name': 'Festa do Divino da Serra', 'city': 'Serra Clara', 'region': 'Centro-Oeste', 'month': 6, 'day': 7, 'duration_days': 2, 'tags': ['faith', 'food'], 'appeal': 8, 'cost': 260, 'story': {'en': 'The flag visits every house in town before the great shared lunch.', 'pt': 'A bandeira visita cada casa da cidade antes do grande almoço partilhado.', 'es': 'La bandera visita cada casa del pueblo antes del gran almuerzo compartido.'}}, {'name': 'Boi da Lagoa', 'city': 'Lagoa Serena', 'region': 'Maranhão', 'month': 6, 'day': 27, 'duration_days': 2, 'tags': ['music', 'dance', 'theater'], 'appeal': 9, 'cost': 380, 'story': {'en': 'The embroidered ox dies and rises again to the beat of matracas by the lagoon.', 'pt': 'O boi bordado morre e ressuscita ao som das matracas à beira da lagoa.', 'es': 'El buey bordado muere y resucita al ritmo de las matracas junto a la laguna.'}}, {'name': 'Congada do Rio Manso', 'city': 'Rio Manso', 'region': 'Minas Gerais', 'month': 5, 'day': 18, 'duration_days': 2, 'tags': ['faith', 'music'], 'appeal': 8, 'cost': 240, 'story': {'en': 'Kings and queens crowned in procession keep a centuries-old promise.', 'pt': 'Reis e rainhas coroados em procissão mantêm uma promessa de séculos.', 'es': 'Reyes y reinas coronados en procesión mantienen una promesa de siglos.'}}, {'name': 'Maracatu do Porto', 'city': 'Porto das Jangadas', 'region': 'Pernambuco', 'month': 7, 'day': 12, 'duration_days': 1, 'tags': ['music', 'dance'], 'appeal': 7, 'cost': 180, 'story': {'en': 'Alfaia drums roll through the old port streets in a cortege of color.', 'pt': 'Tambores alfaia ecoam pelas ruas do porto antigo num cortejo de cores.', 'es': 'Los tambores alfaia resuenan por las calles del puerto antiguo en un cortejo de colores.'}}, {'name': 'Festa da Colheita do Café', 'city': 'Alto Cafezal', 'region': 'Sudeste', 'month': 6, 'day': 14, 'duration_days': 2, 'tags': ['food', 'crafts'], 'appeal': 6, 'cost': 200, 'story': {'en': 'Roasters open their yards and the harvest is blessed with coffee-flower garlands.', 'pt': 'Torrefações abrem seus terreiros e a colheita é abençoada com grinaldas de flor de café.', 'es': 'Los tostaderos abren sus patios y la cosecha se bendice con guirnaldas de flor de café.'}}, {'name': 'Cavalhada das Palmas', 'city': 'Palmas do Campo', 'region': 'Goiás', 'month': 6, 'day': 10, 'duration_days': 2, 'tags': ['theater', 'faith'], 'appeal': 7, 'cost': 300, 'story': {'en': 'Masked knights reenact medieval battles in the town arena.', 'pt': 'Cavaleiros mascarados reencenam batalhas medievais na arena da cidade.', 'es': 'Caballeros enmascarados recrean batallas medievales en la arena del pueblo.'}}]


def _num(v, lo, hi, label):
    if not isinstance(v, (int, float)) or isinstance(v, bool) or not (lo <= v <= hi):
        raise ValueError(f"{label} must be a number {lo}..{hi}")
    return v


def _parse_festival(raw, i):
    if not isinstance(raw, dict):
        raise ValueError(f"festivals[{i}] must be an object")
    for k in ("name", "city", "region"):
        if not isinstance(raw.get(k), str) or not raw[k].strip():
            raise ValueError(f"festivals[{i}].{k} must be a non-empty string")
    month = _num(raw.get("month"), 1, 12, f"festivals[{i}].month")
    day = _num(raw.get("day"), 1, 31, f"festivals[{i}].day")
    duration = _num(raw.get("duration_days", 1), 1, 31, f"festivals[{i}].duration_days")
    appeal = _num(raw.get("appeal"), 0, 10, f"festivals[{i}].appeal")
    cost = raw.get("cost", 0)
    if not isinstance(cost, (int, float)) or isinstance(cost, bool) or cost < 0:
        raise ValueError(f"festivals[{i}].cost must be >= 0")
    tags = raw.get("tags", [])
    if not isinstance(tags, list) or not all(isinstance(t, str) for t in tags):
        raise ValueError(f"festivals[{i}].tags must be a list of strings")
    story = raw.get("story") or {}
    name, city = raw["name"], raw["city"]
    default = {
        "en": f"{name} fills {city} with music, food and street celebration.",
        "pt": f"{name} enche {city} de música, comida e festa na rua.",
        "es": f"{name} llena {city} de música, comida y fiesta en la calle.",
    }
    return {
        "name": name, "city": city, "region": raw["region"],
        "month": int(month), "day": int(day), "duration_days": int(duration),
        "tags": [t.strip().lower() for t in tags],
        "appeal": float(appeal), "cost": float(cost),
        "story": {lang: str(story.get(lang) or default[lang]) for lang in ("en", "pt", "es")},
    }


def score_festival(f, month, interests):
    match = sum(1 for t in f["tags"] if t in interests)
    diff = min(abs(f["month"] - month), 12 - abs(f["month"] - month))
    season = 16 if diff == 0 else 8 if diff == 1 else 0
    return round(f["appeal"] * 6 + min(match * 12, 24) + season, 2)


def guide(data):
    if not isinstance(data, dict):
        raise ValueError("input must be an object {month, days, interests, festivals}")
    month = int(_num(data.get("month"), 1, 12, "month"))
    days = int(_num(data.get("days"), 1, 60, "days"))
    interests_raw = data.get("interests", [])
    if not isinstance(interests_raw, list) or not all(isinstance(x, str) for x in interests_raw):
        raise ValueError("interests must be a list of strings")
    interests = {x.strip().lower() for x in interests_raw}
    festivals_raw = data.get("festivals")
    if not isinstance(festivals_raw, list) or not festivals_raw:
        raise ValueError("festivals must be a non-empty list")
    festivals = [_parse_festival(f, i) for i, f in enumerate(festivals_raw)]
    for f in festivals:
        f["score"] = score_festival(f, month, interests)
    ranked = sorted(festivals, key=lambda f: (-f["score"], f["month"], f["day"], f["name"]))
    # Greedy fit by score into the available days, then chronological order.
    route, used = [], 0
    for f in ranked:
        if used + f["duration_days"] <= days:
            route.append(f)
            used += f["duration_days"]
    route.sort(key=lambda f: (f["month"], f["day"], f["name"]))
    return {
        "month": month, "days": days, "days_used": used,
        "interests": sorted(interests),
        "festivals": ranked, "route": route,
        "total_cost": round(sum(f["cost"] for f in route), 2),
        "count": len(festivals),
    }


def demo_data():
    return {"month": 6, "days": 7, "interests": ["music", "food"],
            "festivals": [dict(f) for f in DEMO_FESTIVALS]}


def chart_svg():
    s = guide(demo_data())
    h = 110 + len(s["festivals"]) * 46
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="860" height="{h}" viewBox="0 0 860 {h}">',
           f'<rect width="860" height="{h}" fill="#07131d"/>',
           '<text x="36" y="48" font-family="sans-serif" font-size="26" font-weight="bold" '
           'fill="#eef8ff">ARA 1366 — festival score (June, music+food)</text>']
    route_names = {f["name"] for f in s["route"]}
    for i, f in enumerate(s["festivals"]):
        y = 84 + i * 46
        bw = round(f["score"] / 100 * 340)
        fill = "#38bdf8" if f["name"] in route_names else "#f0b429"
        out.append(f'<text x="36" y="{y + 17}" font-family="sans-serif" font-size="16" '
                   f'fill="#b7d8ee">{f["name"]}</text>')
        out.append(f'<rect x="380" y="{y}" width="{bw}" height="22" rx="11" fill="{fill}"/>')
        out.append(f'<text x="{392 + bw}" y="{y + 17}" font-family="sans-serif" font-size="16" '
                   f'font-weight="bold" fill="#eef8ff">{f["score"]:.0f}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
