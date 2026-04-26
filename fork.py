import json
from pathlib import Path

src = json.loads(Path("manifest.json").read_text(encoding="utf-8"))
agents = ["claude", "cursor", "codex", "gemini"]
out = []
for s in src:
    out.append(s)
    if s["type"] == "skill":
        for a in agents:
            v = dict(s)
            v["slug"] = f"{s['slug']}-{a}"
            v["agent"] = a
            v["name"] = f"{s['name']} ({a})"
            out.append(v)

Path("manifest_v2.json").write_text(json.dumps(out), encoding="utf-8")
print(f"Forked: {len(src)} -> {len(out)} entries")
