import json
from pathlib import Path

skills = json.loads(Path("manifest.json").read_text(encoding="utf-8"))

HTML = """<!doctype html><html><head><meta charset="utf-8">
<title>Stax Skills Store</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
:root{--bg:#0b0c0f;--p:#14161b;--t:#eaeaea;--m:#8a8f98;--a:#01696f;--b:#22252c}
*{box-sizing:border-box;margin:0;padding:0;font-family:ui-sans-serif,system-ui}
body{background:var(--bg);color:var(--t);line-height:1.5}
header{padding:24px;border-bottom:1px solid var(--b);position:sticky;top:0;background:var(--bg);z-index:9}
.w{max-width:1200px;margin:0 auto;padding:0 16px}
input{width:100%;padding:14px;border-radius:10px;background:var(--p);border:1px solid var(--b);color:var(--t);font-size:16px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:12px;padding:16px 0}
.c{background:var(--p);border:1px solid var(--b);border-radius:12px;padding:14px;cursor:pointer}
.c:hover{border-color:var(--a)}
.n{font-weight:600;font-size:14px;margin-bottom:4px}
.d{color:var(--m);font-size:12px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.t{font-size:11px;color:var(--a);margin-top:8px}
.cnt{color:var(--m);font-size:13px;padding:8px 0}
@media(max-width:600px){.grid{grid-template-columns:1fr}}
</style></head><body>
<header><div class="w"><h1 style="font-size:20px;margin-bottom:12px">Stax · Skills Store</h1>
<input id="q" placeholder="Search skills, MCP servers, agents..."><div class="cnt" id="cnt"></div></div></header>
<main class="w"><div class="grid" id="g"></div></main>
<script>
const D=__DATA__;const $=id=>document.getElementById(id);
function render(q){q=(q||"").toLowerCase();
  const f=D.filter(d=>!q||(d.name+d.desc+(d.source_repo||"")).toLowerCase().includes(q));
  $("cnt").textContent=f.length+" of "+D.length+" skills";
  $("g").innerHTML=f.slice(0,300).map(d=>`<div class="c" onclick="window.open('${d.url||"#"}','_blank')">
    <div class="n">${d.name}</div><div class="d">${d.desc||""}</div>
    <div class="t">${d.source_repo||""} · ${d.type}</div></div>`).join("");
}
$("q").oninput=e=>render(e.target.value);render("");
</script></body></html>"""

Path("store.html").write_text(HTML.replace("__DATA__", json.dumps(skills)), encoding="utf-8")
print(f"✅ Store built: store.html ({Path("store.html").stat().st_size/1024/1024:.1f} MB)")
print("   Open by double-clicking store.html in File Explorer")
