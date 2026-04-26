import os, re, json, hashlib, glob
from pathlib import Path

ROOT = Path(".")
out = []
seen = set()

def slugify(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]
    return f"{s}-{hashlib.md5(s.encode()).hexdigest()[:6]}"

# 1) Harvest every SKILL.md (full content)
for p in ROOT.rglob("SKILL.md"):
    try:
        c = p.read_text(encoding="utf-8", errors="ignore")
        name_m = re.search(r"^name:\s*(.+)$", c, re.M)
        desc_m = re.search(r"^description:\s*(.+)$", c, re.M)
        name = (name_m.group(1).strip() if name_m else p.parent.name)
        desc = (desc_m.group(1).strip() if desc_m else "")[:300]
        h = hashlib.md5((name+desc[:60]).lower().encode()).hexdigest()
        if h in seen: continue
        seen.add(h)
        out.append({
            "slug": slugify(name),
            "name": name,
            "desc": desc,
            "category": p.parts[1] if len(p.parts) > 1 else "misc",
            "source_repo": p.parts[0] if len(p.parts) else "",
            "source_path": str(p).replace("\\","/"),
            "type": "skill",
            "content": c[:8000],
        })
    except: pass

# 2) Harvest list-style entries from README.md files (links + descriptions)
LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)\s*[-–—:]?\s*([^\n]{0,300})")
for p in ROOT.rglob("README.md"):
    try:
        text = p.read_text(encoding="utf-8", errors="ignore")
        for m in LINK_RE.finditer(text):
            name, url, desc = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
            if "github.com" not in url and "anthropic" not in url and "modelcontext" not in url: 
                continue
            if len(name) < 3 or len(name) > 80: continue
            h = hashlib.md5((name+url).lower().encode()).hexdigest()
            if h in seen: continue
            seen.add(h)
            out.append({
                "slug": slugify(name),
                "name": name,
                "desc": desc[:300],
                "url": url,
                "category": "mcp" if "mcp" in p.parts[0].lower() else "skill",
                "source_repo": p.parts[0] if len(p.parts) else "",
                "source_path": str(p).replace("\\","/"),
                "type": "link",
            })
    except: pass

# 3) Save manifest
Path("manifest.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

# 4) Save lightweight CSV for browsing
import csv
with open("manifest.csv","w",newline="",encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["slug","name","desc","category","type","source_repo","url"])
    w.writeheader()
    for r in out: w.writerow({k:r.get(k,"") for k in ["slug","name","desc","category","type","source_repo","url"]})

print(f"\n✅ Ingested {len(out)} unique entries")
print(f"   Full skills (with content): {sum(1 for r in out if r['type']=='skill')}")
print(f"   Linked entries:             {sum(1 for r in out if r['type']=='link')}")
print(f"   Files written:              manifest.json, manifest.csv")
