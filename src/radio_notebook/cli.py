import json, sys
from .core import demo, plan, grafico_svg
def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv)
    lang="en"
    if "--lang" in args:
        i=args.index("--lang"); lang=args[i+1] if i+1<len(args) else "en"; del args[i:i+2]
    cmd=args[0] if args else "demo"
    if cmd=="--version": print("ara1434 1.0.0"); return 0
    if cmd=="demo":
        d=demo(); titles={"en":"Radio Telescope Notebook","pt":"Caderno de Radiotelescópio","es":"Cuaderno de Radiotelescopio"}
        print(f"ARA 1434 — {titles.get(lang,titles['en'])} (demo, 2026-12-18)")
        for r in d["observations"]:
            print(f"- {r['target']:<22} {r['band']:<4} {r['freq_mhz']:>9.1f} MHz  lambda {r['wavelength_cm']:>7.2f} cm  res {r['resolution_arcsec']:>8.2f} arcsec  {r['minutes']:.0f} min")
        s=d["summary"]; print(f"{s['targets']} targets · {s['total_minutes']:.0f} min · bands {s['bands_used']} · protected {s['protected_targets']}")
        return 0
    if cmd=="plan":
        with open(args[1],encoding="utf-8") as f: data=json.load(f)
        print(json.dumps(plan(data["observations"]),indent=2,ensure_ascii=False)); return 0
    if cmd=="grafico":
        out=args[1] if len(args)>1 else "assets/grafico.svg"
        with open(out,"w",encoding="utf-8",newline="\n") as f: f.write(grafico_svg())
        print(out); return 0
    if cmd=="serve":
        from .server import serve; serve(); return 0
    print("usage: ara1434 [demo|plan FILE|grafico [OUT]|serve|--version] [--lang en|pt|es]",file=sys.stderr); return 2
