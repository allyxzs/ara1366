import argparse, json, sys
from .core import guide, demo_data, chart_svg
from .server import serve

TITLES = {"en": "ARA 1366 — Popular Festivals Guide (demo, 2026-12-17)",
          "pt": "ARA 1366 — Guia de Festas Populares (demo, 2026-12-17)",
          "es": "ARA 1366 — Guía de Fiestas Populares (demo, 2026-12-17)"}


def show(summary, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for f in summary["route"]:
        print(f"- {f['month']:02d}/{f['day']:02d} {f['name']:<26} {f['city']:<20} "
              f"score {f['score']:>5.1f}  {f['duration_days']}d  R$ {f['cost']:.0f}")
    print(f"route: {len(summary['route'])} stops · {summary['days_used']}/{summary['days']} days · "
          f"total est. R$ {summary['total_cost']:.0f} · {summary['count']} festivals scored")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1366 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1366")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "guide", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(guide(demo_data()), a.lang)
        return 0
    if a.cmd == "guide":
        if not a.arg:
            print("usage: ara1366 guide exemplo/festas.json", file=sys.stderr)
            return 2
        with open(a.arg, encoding="utf-8") as fh:
            data = json.load(fh)
        show(guide(data), a.lang)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(chart_svg())
        print("wrote", out)
        return 0
    if a.cmd == "serve":
        serve()
        return 0
    return 2
