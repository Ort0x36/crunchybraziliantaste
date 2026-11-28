"""Gera ../index.html, favicon.svg, logo.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de <projeto>/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import pathlib, random, sys
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
sys.path.insert(0, str(HERE))
from logo import logo
SITE = "https://crunchybraziliantaste.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

TINTA = "#3B342E"; CREME = "#FFF8E3"
# Selo redesenhado em vetor (assets-src/logo.py), igual ao do Instagram.
MARCA = logo(TINTA)
MARCA_CLARA = logo(CREME)
ICONE = logo(TINTA, fundo=CREME)


def rasgado(seed, amp=0.018, passos=38, lados="trbl"):
    """Contorno de papel rasgado em objectBoundingBox (0..1). Lados fora de `lados` ficam retos."""
    r = random.Random(seed); pts = []
    def borda(x0, y0, x1, y1, nx, ny, ativo):
        for i in range(passos):
            t = i / passos
            d = (r.uniform(0.15, 1) * amp) if ativo else 0
            if ativo and i % 3 == 0: d *= 1.8
            pts.append((x0 + (x1 - x0) * t + nx * d, y0 + (y1 - y0) * t + ny * d))
    borda(0, 0, 1, 0, 0, 1, "t" in lados)
    borda(1, 0, 1, 1, -1, 0, "r" in lados)
    borda(1, 1, 0, 1, 0, -1, "b" in lados)
    borda(0, 1, 0, 0, 1, 0, "l" in lados)
    return "M" + " L".join(f"{x:.4f} {y:.4f}" for x, y in pts) + "Z"


def faixa_rasgada(seed, w=1440, h=40, n=70):
    """Borda de cima de uma seção, rasgada (viewBox 0 0 w h), preenchida até embaixo."""
    r = random.Random(seed); pts = []
    for i in range(n + 1):
        x = w * i / n; y = h * (0.35 + r.uniform(-0.28, 0.28)) + (6 if i % 4 == 0 else 0)
        pts.append(f"{x:.1f} {y:.1f}")
    return f"M0 {h} L" + " L".join(pts) + f" L{w} {h}Z"


I = {
 "MARCA": MARCA, "MARCA_CLARA": MARCA_CLARA,
 "MARCA_PIN": MARCA.replace('<svg ', '<svg x="196" y="138" width="44" height="44" ', 1),
 "RASGO_A": rasgado(3), "RASGO_B": rasgado(11, amp=0.022), "RASGO_C": rasgado(29, amp=0.03, passos=26),
 "RASGO_P": rasgado(13, amp=0.007, passos=60),
 "RASGO_BAIXO": rasgado(7, amp=0.012, passos=40, lados="b"),
 "FAIXA_1": faixa_rasgada(5), "FAIXA_2": faixa_rasgada(17), "FAIXA_3": faixa_rasgada(23), "FAIXA_4": faixa_rasgada(31),
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg>',
 "BAG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round" aria-hidden="true"><path d="M5 8h14l-1.2 12.2a1 1 0 0 1-1 .8H7.2a1 1 0 0 1-1-.8z"/><path d="M9 10V6.5a3 3 0 0 1 6 0V10"/></svg>',
 "FESTA": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l5.5-14 8.5 8.5z"/><path d="M14 4.5c1-1 2.5-1 3 .5M19 9c1.2-.6 2.4.2 2 1.6M16 2v1.5M21.5 6H20"/></svg>',
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
svgx = lambda s: s.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
(SITE_DIR / "favicon.svg").write_text(svgx(ICONE), encoding="utf-8")
(SITE_DIR / "logo.svg").write_text(svgx(logo(TINTA, fundo=CREME)), encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
