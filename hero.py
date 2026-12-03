"""Draws hero.svg: every trading day of 2020 against the 99 % VaR of my model.

Needs the quant-portfolio repo next to this one. Run:  python hero.py
"""
import sys
from pathlib import Path

import pandas as pd
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'quant-portfolio'))
from qp import risk as R
from qp.data import load_prices

PALE, PINE, DEEP, RED = '#C9E4D8', '#2F6B5E', '#0A2E3A', '#E0452F'
W, H, ZERO, SCALE = 1200, 490, 158, 1650          # SCALE: pixels per 100 % return
FONT = 'C:/Windows/Fonts/bahnschrift.ttf'


def outline(text, size, x, y, fill, weight=700, width=100):
    """Text as paths, so it looks the same on every computer."""
    font = instantiateVariableFont(TTFont(FONT), {'wght': weight, 'wdth': width})
    glyphs, cmap, k = font.getGlyphSet(), font.getBestCmap(), size / font['head'].unitsPerEm
    out, pos = [], 0
    for ch in text:
        g = cmap[ord(ch)]
        pen = SVGPathPen(glyphs, ntos=lambda v: f'{v:.0f}')
        glyphs[g].draw(pen)
        if pen.getCommands():
            out.append(f'<path transform="translate({pos} 0)" d="{pen.getCommands()}"/>')
        pos += glyphs[g].width
    return f'<g fill="{fill}" transform="translate({x} {y}) scale({k:.5f} {-k:.5f})">{"".join(out)}</g>'


def main():
    w = pd.Series({'SPY': 0.5, 'QQQ': 0.3, 'SMH': 0.2})
    port = load_prices()[w.index].pct_change().dropna() @ w
    var = R.rolling_var(port, 0.99, 500)['Filtered historical (FHS)'].loc['2020']
    ret = port.loc[var.index]
    n, step = len(ret), W / len(ret)
    hits = ret < -var

    edge = ' '.join(f'L{i * step:.1f} {ZERO + v * SCALE:.1f}H{(i + 1) * step:.1f}' for i, v in enumerate(var))
    bars = []
    for i, (r, hit) in enumerate(zip(ret, hits)):
        top, height = ZERO - max(r, 0) * SCALE, max(abs(r) * SCALE, 1)
        bars.append(f'<rect x="{i * step + .7:.1f}" y="{top:.1f}" width="{step - 1.4:.1f}" '
                    f'height="{height:.1f}" fill="{RED if hit else PINE}"/>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
<title id="t">Alberto Dorado. Daily returns in 2020 against the 99 % VaR of the model.</title>
<rect width="{W}" height="{H}" fill="{PALE}"/>
<path d="M0 {H} {edge} V{H}Z" fill="{DEEP}"/>
{"".join(bars)}
{outline('Alberto Dorado', 98, 478, 430, PALE, 600)}
</svg>
'''
    (HERE / 'hero.svg').write_text(svg, encoding='utf-8', newline='\n')
    print(f'{n} days, {int(hits.sum())} beyond VaR, worst {ret.min():.1%} on {ret.idxmin():%d %b}, {len(svg) // 1024} KB')


if __name__ == '__main__':
    main()
