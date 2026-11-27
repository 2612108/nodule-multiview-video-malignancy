"""Verify DOIs via Crossref (metadata only) -> refs_cache.json"""
import json, sys, urllib.request, urllib.parse, os
C = "refs_cache.json"; cache = json.load(open(C)) if os.path.exists(C) else {}
def get(doi):
    if doi in cache: return cache[doi]
    try:
        r = json.load(urllib.request.urlopen(urllib.request.Request("https://api.crossref.org/works/" + urllib.parse.quote(doi), headers={"User-Agent": "refcheck/1.0"}), timeout=30))["message"]
        m = dict(title=(r.get("title") or [""])[0], journal=(r.get("container-title") or [""])[0], short=(r.get("short-container-title") or [""])[0],
                 year=(r.get("issued", {}).get("date-parts") or [[None]])[0][0], volume=r.get("volume"), issue=r.get("issue"), page=r.get("page") or r.get("article-number"),
                 authors=[(a.get("family"), a.get("given")) for a in r.get("author", [])], type=r.get("type"))
    except Exception as e: m = dict(error=str(e))
    cache[doi] = m; json.dump(cache, open(C, "w"), indent=1); return m
if __name__ == "__main__":
    for d in sys.argv[1:]:
        m = get(d); print(d, "|", m.get("year"), "|", m.get("short") or m.get("journal"), "|", m.get("title", m.get("error"))[:110], "|", m.get("authors", [])[:1])
