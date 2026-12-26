"""Build the readable manuscript parts and the statistics sheet from the Landini-Stolfi interlinear file.
Uses only the complete transcription by Takeshi Takahashi (transcriber code H), in EVA.
Run once: python tools/build_manuscript.py"""
import collections
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "manuscript", "LSI_ivtff_0d_fixed.txt")
SECTION = {"H": "herbal", "A": "astronomical", "C": "cosmological", "Z": "zodiac", "B": "biological (bathing figures)",
           "P": "pharmaceutical", "S": "stars / short paragraphs ('recipes')", "T": "text only"}
LOCUS = {"P": "paragraph", "L": "label", "C": "text in circle", "R": "text along radius"}


def clean(t):
    t = re.sub(r"\{[^}]*\}", "", t)          # comments
    t = t.replace("<->", " ")                # a drawing interrupts the line: this is a word break (IVTFF, table 11)
    t = re.sub(r"<[^>]*>", "", t)            # inline markers
    t = t.replace("!", "").replace("%", "")  # fillers
    t = re.sub(r"[.,]+", " ", t)             # word separators (certain and uncertain)
    t = t.replace("-", " ").replace("=", "")
    return re.sub(r"\s+", " ", t).strip()


pages, cur = [], None
for raw in open(SRC, encoding="latin-1"):
    line = raw.rstrip("\n")
    m = re.match(r"^<(f\d+[rv]\d*)>\s*<!(.*?)>", line)
    if m:
        attrs = dict(re.findall(r"\$(\w)=(\w+)", m.group(2)))
        cur = {"folio": m.group(1), "attrs": attrs, "lines": []}
        pages.append(cur)
        continue
    m = re.match(r"^<(f\d+[rv]\d*)\.([^,;>]+),([-@+*=&~]?)(\w)(\w*);H>\s*(.*)$", line)
    if m and cur and m.group(1) == cur["folio"]:
        txt = clean(m.group(6))
        if txt:
            cur["lines"].append((m.group(2), m.group(4), txt))

pages = [p for p in pages if p["lines"]]
quires = collections.OrderedDict()
for p in pages:
    quires.setdefault(p["attrs"].get("Q", "?"), []).append(p)

outdir = os.path.join(ROOT, "book", "chapters")
os.makedirs(outdir, exist_ok=True)
for f in os.listdir(outdir):
    os.remove(os.path.join(outdir, f))
summaries, words_by_sec, all_words = {}, collections.defaultdict(list), []
for i, (q, ps) in enumerate(quires.items()):
    secs = sorted({SECTION.get(p["attrs"].get("I", ""), "?") for p in ps})
    title = f"# Quire {q} — folios {ps[0]['folio']} to {ps[-1]['folio']} ({', '.join(secs)})"
    blocks = [title]
    for p in ps:
        a = p["attrs"]
        head = (f"## Page {p['folio']} — section: {SECTION.get(a.get('I', ''), '?')}; "
                f"Currier language: {a.get('L', '?')}; scribe (Currier's hand): {a.get('H', '?')}")
        body = []
        for num, kind, txt in p["lines"]:
            tag = "" if kind == "P" else f" [{LOCUS.get(kind, kind)}]"
            body.append(f"{p['folio']}.{num}{tag}: {txt}")
            ws = txt.split()
            all_words.extend(ws)
            words_by_sec[SECTION.get(a.get("I", ""), "?")].extend(ws)
        blocks.append(head + "\n" + "\n".join(body))
    cid = f"{i:02d}"
    open(os.path.join(outdir, cid + ".md"), "w", encoding="utf-8").write("\n\n".join(blocks) + "\n")
    summaries[cid] = (f"Quire {q}: {len(ps)} pages with text ({ps[0]['folio']}–{ps[-1]['folio']}), "
                      f"sections: {', '.join(secs)}. Text in EVA transliteration (Takahashi 1998). "
                      "Each line is labelled folio.line; labels and circular texts are marked.")
json.dump(summaries, open(os.path.join(ROOT, "book", "summaries.json"), "w"), indent=1)

# statistics sheet: facts computed from the transcription, the same for every researcher
NOTE = ("Correction of the text, 26 December 2026 (made by the forum setup). Until that day the text given to the researchers "
        "had two mistakes of preparation. 1) Where a drawing interrupts a line, the words on its two sides had been joined into "
        "one: this happened in 876 places (example: f75v.3 read 'olchedydaiin', the transcription has 'olchedy', the drawing, "
        "'daiin'). 2) 325 labels, most of them in the zodiac pages, were missing. Both are corrected, and every figure below is "
        "recomputed. The number of each part and the pages it contains have not changed. Lines, positions and counts given in "
        "posts written before the correction refer to the earlier text. The hand given for each page is Currier's (the earlier "
        "text called it Davis's).")
cw = collections.Counter(all_words)
chars = collections.Counter("".join(all_words))
lens = collections.Counter(len(w) for w in all_words)
lines = [NOTE, "",
         f"Computed by the forum setup from the Takahashi transcription (EVA). Pages with text: {len(pages)}. "
         f"Word tokens: {len(all_words)}. Distinct words: {len(cw)}. Words occurring once: {sum(1 for v in cw.values() if v == 1)}.",
         "Most frequent words (count): " + ", ".join(f"{w} {n}" for w, n in cw.most_common(40)),
         "EVA character frequencies (count): " + ", ".join(f"{c} {n}" for c, n in chars.most_common()),
         "Word length distribution (letters: count): " + ", ".join(f"{k}: {lens[k]}" for k in sorted(lens)),
         "By section (tokens / distinct words / top 8 words):"]
for s, ws in sorted(words_by_sec.items(), key=lambda x: -len(x[1])):
    c = collections.Counter(ws)
    lines.append(f"- {s}: {len(ws)} / {len(c)} / " + ", ".join(f"{w} {n}" for w, n in c.most_common(8)))
open(os.path.join(ROOT, "book", "statistics.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(len(pages), "pages,", len(quires), "quires,", len(all_words), "words")
