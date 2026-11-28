"""Selo Crunchy em vetor, redesenhado a partir do logo do Instagram @crunchybraziliantaste:
anel duplo, chapéu de chef, "Crunchy" (curvas da Kurale, OFL, engrossada), "Brazilian taste"
(curvas da Nunito Sans SemiBold, OFL), o traço de pincel com o fouet e as 3 estrelas.
logo(cor) devolve o <svg> com a tinta pedida (o original é grafite sobre creme)."""
import math, pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

F = pathlib.Path(__file__).resolve().parent / "fontes-logo"


def palavra(fonte, texto, x0, base, alt_cap=None, largura=None, tamanho=None, track=0.0):
    """Devolve o path SVG do texto, encaixado em largura e/ou altura de maiúscula."""
    f = TTFont(str(F / fonte)); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    # medidas em unidades da fonte
    x = 0; caixas = []
    for ch in texto:
        g = cmap[ord(ch)]; bp = BoundsPen(gs); gs[g].draw(bp)
        caixas.append((g, x)); x += gs[g].width + track * upm
    larg_u = x - track * upm
    bp = BoundsPen(gs); gs[cmap[ord(texto[0])]].draw(bp); cap_u = bp.bounds[3] if bp.bounds else upm * .7
    sy = (alt_cap / cap_u) if alt_cap else (tamanho / upm)
    sx = (largura / larg_u) if largura else sy
    pen = SVGPathPen(gs)
    for g, gx in caixas:
        tp = TransformPen(pen, (sx, 0, 0, -sy, x0 + gx * sx, base)); gs[g].draw(tp)
    import re
    d = re.sub(r"-?\d+\.\d+", lambda m: f"{float(m.group()):.1f}".rstrip("0").rstrip("."), pen.getCommands())
    return d, larg_u * sx


def arco(r, a0, a1):
    p = lambda a: (100 + r * math.cos(math.radians(a)), 100 + r * math.sin(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    grande = 1 if (a1 - a0) % 360 > 180 else 0
    return f"M{x0:.2f} {y0:.2f} A{r} {r} 0 {grande} 1 {x1:.2f} {y1:.2f}"


def estrela(cx, cy, r):
    pts = []
    for i in range(10):
        a = math.radians(-90 + i * 36); rr = r if i % 2 == 0 else r * .45
        pts.append(f"{cx + rr * math.cos(a):.2f} {cy + rr * math.sin(a):.2f}")
    return "M" + " L".join(pts) + "Z"


CRUNCHY, _ = palavra("Kurale-Regular.ttf", "Crunchy", 14, 109, alt_cap=37, largura=172, track=-0.01)
SUB, _ = palavra("NunitoSans-SemiBold.ttf", "Brazilian taste", 47, 122.5, tamanho=10.6, track=0.035)

ANEIS = (arco(86, 199, 341) + " " + arco(86, 27, 153))
ANEIS_FINOS = (arco(77, 200, 340) + " " + arco(77, 32, 148))
CHAPEU = ("M87 66.5 C78 66 74.5 55 82 50.5 C81 41 93 36.5 99.5 42.5 C104 35.5 118 38 117.5 48.5 "
          "C126 51 124.5 64 114 66.5 Z M88 66.5 V75.5 H113 V66.5")
TRACO = "M3 138.5 C48 126 118 132 188 114.5 C189 115.6 189 116.6 188.2 117.6 C124 139 52 134 3.8 141.4 Z"
FOUET = ("M140.5 124.5 C141.5 118 150 115.5 152.5 119.5 C154.5 123 149.5 125.5 147.5 122.5 "
         "M156 117.5 C158 113 163.5 112 164 115.5 C164.5 118.5 160 119.5 159.5 117 "
         "M150.8 113.6 l1.6 -1.8 M161 109.5 l1.2 -2")
ESTRELAS = estrela(88.5, 154, 4.6) + estrela(103, 151.5, 6.4) + estrela(117.5, 154, 4.6)


def logo(cor="#3B342E", fundo=None, rotulo="Crunchy Brazilian taste"):
    f = f'<circle cx="100" cy="100" r="97" fill="{fundo}"/>' if fundo else ""
    return (f'<svg viewBox="0 0 200 200" role="img" aria-label="{rotulo}">{f}'
            f'<g fill="none" stroke="{cor}" stroke-linecap="round">'
            f'<path d="{ANEIS}" stroke-width="5"/><path d="{ANEIS_FINOS}" stroke-width="1.6"/>'
            f'<path d="{CHAPEU}" stroke-width="2.6" stroke-linejoin="round"/>'
            f'<path d="{FOUET}" stroke-width="1.7"/></g>'
            f'<g fill="{cor}"><path d="{CRUNCHY}" stroke="{cor}" stroke-width="2.1" stroke-linejoin="round"/>'
            f'<path d="{SUB}"/><path d="{TRACO}"/><path d="{ESTRELAS}"/></g></svg>')


if __name__ == "__main__":
    out = pathlib.Path(__file__).resolve().parent / "logo-teste.svg"
    out.write_text(logo(fundo="#FFF8E3").replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" ', 1))
    print(out)
