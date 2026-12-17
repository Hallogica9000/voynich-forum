"""Download the herbal pages of the Voynich manuscript from Yale's IIIF service (experiment, not part of the forum)."""
import json, os, re, sys, time, urllib.request

MANIFEST = "https://collections.library.yale.edu/manifests/2002046"
OUT = sys.argv[1]
WIDTH = 1000
os.makedirs(OUT, exist_ok=True)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "voynich-forum-experiment"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()


man = json.loads(get(MANIFEST))
canvases = man.get("items") or man["sequences"][0]["canvases"]
index = {}
for c in canvases:
    lab = c.get("label")
    if isinstance(lab, dict):
        lab = next(iter(lab.values()))[0]
    lab = str(lab)
    if "items" in c:  # IIIF v3
        body = c["items"][0]["items"][0]["body"]
        svc = body.get("service", [{}])
        svc = svc[0] if isinstance(svc, list) else svc
        sid = svc.get("id") or svc.get("@id")
    else:  # v2
        sid = c["images"][0]["resource"]["service"]["@id"]
    index[lab] = sid
json.dump(index, open(os.path.join(OUT, "_labels.json"), "w"), indent=1)

want = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "herbal_pages.json")))
missing = []
for pg in want:
    key = pg[1:]  # f1v -> 1v
    norm = {l: re.sub(r"[^0-9a-z]", "", l.lower()) for l in index}
    exact = [l for l, n in norm.items() if n in (key, "f" + key, "folio" + key)]
    cands = [l for l, n in norm.items() if n.endswith(key)]
    lab = (exact or cands or [None])[0]
    if not lab:
        missing.append(pg)
        continue
    fn = os.path.join(OUT, pg + ".jpg")
    if not os.path.exists(fn):
        open(fn, "wb").write(get(f"{index[lab].rstrip('/')}/full/{WIDTH},/0/default.jpg"))
        time.sleep(0.5)
    print(pg, "<-", lab)
print("missing:", missing)
