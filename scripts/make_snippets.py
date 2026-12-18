#!/usr/bin/env python3
"""Cut evidence snippets: data/snippets/way<WAY>.jpg.

One 300x300 px JPG per proposal building, cut from the scan at the
position of the FIRST evidence note of the proposal. Page is rendered at
300 dpi; the crop is centred on (x_pct, y_pct) of the page.
Needs: pdftoppm (poppler), Pillow.  Run from the repository root:

  python3 scripts/make_snippets.py A1 A2 A3 A4 B1 B2 B3 B4   # sectors to cut
  python3 scripts/make_snippets.py --check B1       # list stale/missing only

Evidence ids: "N4" (single team on the sheet) or "2:H25" (team:id).
"""
import csv, json, os, subprocess, sys, tempfile
from PIL import Image

# sector -> list of (team, pdf, page, transcription csv)
SHEETS = {
    "A1": [(0, "src/team0.pdf", 2, "data/team0-A1/transcription-team0-A1.csv")],
    "A2": [(0, "src/team0.pdf", 3, "data/team0-A2/transcription-team0-A2.csv")],
    "A3": [(3, "src/team3.pdf", 4, "data/team3-A3/transcription-team3-A3.csv"),
           (4, "src/team4.pdf", 4, "data/team4-A3/transcription-team4-A3.csv")],
    "A4": [(4, "src/team4.pdf", 5, "data/team4-A4/transcription-team4-A4.csv")],
    "B1": [(1, "src/team1.pdf", 6, "data/team1-B1/transcription-team1-B1.csv")],
    "B2": [(0, "src/team0.pdf", 7, "data/team0-B2/transcription-team0-B2.csv"),
           (2, "src/team2.pdf", 7, "data/team2-B2/transcription-team2-B2.csv")],
    "B3": [(5, "src/team5.pdf", 8, "data/team5-B3/transcription-team5-B3.csv")],
    "B4": [(5, "src/team5.pdf", 9, "data/team5-B4/transcription-team5-B4.csv"),
           (6, "src/team6.pdf", 9, "data/team6-B4/transcription-team6-B4.csv")],
}
DPI, SIZE = 300, 300


def render(pdf, page, tmp):
    out = os.path.join(tmp, f"{os.path.basename(pdf)}-{page}")
    subprocess.check_call(["pdftoppm", "-r", str(DPI), "-f", str(page), "-l", str(page),
                           "-png", pdf, out])
    name = [f for f in os.listdir(tmp) if f.startswith(os.path.basename(out))][0]
    return Image.open(os.path.join(tmp, name)).convert("RGB")


def main(argv):
    check = "--check" in argv
    sectors = [a for a in argv if a in SHEETS]
    for sec in sectors:
        pf = "data/team0-A2/proposals-team0-A2.json" if sec == "A2" else f"data/proposals-{sec}.json"
        props = json.load(open(pf))["proposals"]
        sheets = {t: (pdf, pg, {r["id"]: r for r in csv.DictReader(open(c, encoding="utf-8"))})
                  for t, pdf, pg, c in SHEETS[sec]}
        single = len(sheets) == 1
        with tempfile.TemporaryDirectory() as tmp:
            pages = {}
            for p in props:
                ev = p["evidence"][0]
                team, nid = (list(sheets)[0], ev) if single else (int(ev.split(":")[0]), ev.split(":")[1])
                pdf, pg, rows = sheets[team]
                r = rows[nid]
                dest = f"data/snippets/way{p['way']}.jpg"
                if check:
                    print(sec, p["way"], ev, "exists" if os.path.exists(dest) else "MISSING")
                    continue
                if team not in pages:
                    pages[team] = render(pdf, pg, tmp)
                im = pages[team]
                W, H = im.size
                x0, y0 = int(float(r["x_pct"]) / 100 * W) - SIZE // 2, int(float(r["y_pct"]) / 100 * H) - SIZE // 2
                im.crop((x0, y0, x0 + SIZE, y0 + SIZE)).save(dest, quality=85)
                print("cut", dest, ev)


if __name__ == "__main__":
    main(sys.argv[1:])
