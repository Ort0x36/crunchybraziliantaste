"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Selo grande, nome, frase do que é, foto real da coxinha em papel rasgado, selos verdadeiros (nota 5,0, Coolock Village)."""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
sys.path.insert(0, str(HERE))
from logo import logo
from build import rasgado
SELO = logo("#3B342E", fundo="#FFF8E3")
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Nunito+Sans:opsz,wght@6..12,800;6..12,900&family=Yeseva+One&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#CBA98D;font-family:"Nunito Sans",sans-serif;color:#3B342E;position:relative}}
.grao{{position:absolute;inset:0;background:radial-gradient(circle at 15% 15%,rgba(255,255,255,.22),transparent 45%),radial-gradient(circle at 90% 85%,rgba(122,85,55,.25),transparent 50%)}}
.papel{{position:absolute;left:36px;top:36px;width:640px;height:558px;background:#FFF8E3;clip-path:url(#r1);transform:rotate(-1.5deg)}}
.txt{{position:absolute;left:84px;top:70px;width:560px}}
.selo{{width:170px;height:170px;margin-bottom:14px}} .selo svg{{width:100%;height:100%}}
h1{{font-family:"Yeseva One",serif;font-weight:400;font-size:62px;line-height:1.02}}
p{{font-size:30px;font-weight:800;line-height:1.25;margin-top:14px;color:#5A4C41}}
.chips{{display:flex;gap:12px;margin-top:24px}}
.chip{{background:#3B342E;color:#FFF8E3;font-weight:900;font-size:24px;padding:10px 18px;border-radius:12px}}
.chip b{{color:#E8B33C}}
.foto{{position:absolute;right:28px;top:40px;width:520px;height:480px;transform:rotate(4deg);filter:drop-shadow(0 18px 20px rgba(0,0,0,.35))}}
.foto img{{width:100%;height:100%;object-fit:cover;clip-path:url(#r2)}}
.fb{{position:absolute;right:24px;top:22px;width:170px;height:190px;transform:rotate(7deg);filter:drop-shadow(0 12px 14px rgba(0,0,0,.35))}}
.fb img{{width:100%;height:100%;object-fit:cover;clip-path:url(#r3)}}
.kit{{position:absolute;right:40px;bottom:40px;background:#FFFDF6;border:3px solid #3B342E;padding:10px 18px;font-weight:900;font-size:24px;transform:rotate(-3deg);box-shadow:0 5px 0 #3B342E}}
.kit b{{font-family:"Yeseva One",serif;font-weight:400;font-size:30px;color:#7A5537}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs>
<clipPath id="r1" clipPathUnits="objectBoundingBox"><path d="{rasgado(41, amp=.02)}"/></clipPath>
<clipPath id="r2" clipPathUnits="objectBoundingBox"><path d="{rasgado(3)}"/></clipPath>
<clipPath id="r3" clipPathUnits="objectBoundingBox"><path d="{rasgado(11, amp=.03)}"/></clipPath></defs></svg>
<div class="grao"></div>
<div class="foto"><img src="{IMG}/coxinha-aberta.jpg"></div>
<div class="papel"></div>
<div class="fb"><img src="{IMG}/brigadeiro.jpg"></div>
<div class="txt"><div class="selo">{SELO}</div>
<h1>Crunchy Brazilian Taste</h1>
<p>Mini salgados, docinhos and party kits</p>
<div class="chips"><span class="chip"><b>5.0</b> on Google</span><span class="chip">Coolock Village, D5</span></div></div>
<div class="kit"><b>Plan your party</b> on WhatsApp</div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=84); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
