"""Draws the images of the profile from the data and code in quant-portfolio.

Needs the quant-portfolio repo next to this one. Run:  python draw.py
"""
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = Path(__file__).resolve().parent
QP = HERE.parent / 'quant-portfolio'
sys.path.insert(0, str(QP))
from qp import factors as F, optimize as O, options as OP, risk as R
from qp.data import load_prices

RED, VIOLET, BLUE, MINT, WHITE = '#FF5C5C', '#7D78FF', '#27A8F2', '#7DF0BF', '#EEF9F5'
FONT = 'C:/Windows/Fonts/bahnschrift.ttf'
STYLE = '''<style>
.p{fill:none;stroke-linecap:round;stroke-dasharray:5 115;animation:run 7s linear infinite backwards}
.d{stroke-dasharray:100;animation:draw 2.6s cubic-bezier(.3,0,.2,1) backwards}
.g{transform-box:fill-box;transform-origin:left;animation:grow .9s 1.9s ease-out backwards}
.b{animation:blink 3s ease-in-out infinite}
@keyframes run{from{stroke-dashoffset:8}to{stroke-dashoffset:-112}}
@keyframes draw{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}
@keyframes grow{from{transform:scaleX(0)}}
@keyframes blink{50%{opacity:.6}}
@media (prefers-reduced-motion:reduce){.p{display:none}.d,.g,.b{animation:none}}
</style>'''
_fonts = {}


def mix(t, stops=(VIOLET, BLUE, MINT)):
    """Colour at position t (0 to 1) of a scale."""
    t = min(max(t, 0), 1) * (len(stops) - 1)
    i = min(int(t), len(stops) - 2)
    a, b = ([int(s[j:j + 2], 16) for j in (1, 3, 5)] for s in stops[i:i + 2])
    return '#' + ''.join(f'{round(x + (y - x) * (t - i)):02x}' for x, y in zip(a, b))


def text(s, size, x, y, fill=WHITE, weight=400, end=False):
    """Text as paths, so it looks the same on every computer."""
    if weight not in _fonts:
        _fonts[weight] = instantiateVariableFont(TTFont(FONT), {'wght': weight, 'wdth': 100})
    font = _fonts[weight]
    glyphs, cmap, k = font.getGlyphSet(), font.getBestCmap(), size / font['head'].unitsPerEm
    out, pos = [], 0
    for ch in s:
        g, pen = cmap[ord(ch)], SVGPathPen(glyphs, ntos=lambda v: f'{v:.0f}')
        glyphs[g].draw(pen)
        if pen.getCommands():
            out.append(f'<path transform="translate({pos} 0)" d="{pen.getCommands()}"/>')
        pos += glyphs[g].width
    x -= pos * k if end else 0
    return f'<g fill="{fill}" transform="translate({x:.1f} {y}) scale({k:.5f} {-k:.5f})">{"".join(out)}</g>'


def line(xs, ys):
    return 'M' + 'L'.join(f'{x:.0f} {y:.1f}' for x, y in zip(xs, ys))


def curve(d, color, width=2.0, opacity=1.0, pulse=None, secs=7):
    """A line and, if pulse is given (0 to 1), a light running along it from that point."""
    out = f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-opacity="{opacity}" stroke-linejoin="round"/>'
    if pulse is not None:
        out += (f'<path class="p" pathLength="100" d="{d}" stroke="{WHITE}" stroke-width="{width + 1.2}" '
                f'style="animation-duration:{secs}s;animation-delay:{-pulse * secs:.2f}s"/>')
    return out


def save(name, w, h, title, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img"><title>{title}</title>{STYLE}'
           f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0C1B33"/>'
           f'<stop offset="1" stop-color="#06292E"/></linearGradient><clipPath id="c"><rect width="{w}" height="{h}" rx="14"/></clipPath></defs>'
           f'<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="url(#bg)"/>{body}</g></svg>\n')
    (HERE / 'img' / f'{name}.svg').write_text(svg, encoding='utf-8', newline='\n')
    print(f'{name}: {len(svg) // 1024} KB')


def hero(port):
    """One year simulated many times by resampling the real daily returns."""
    rng, n, days, k = np.random.default_rng(7), 200, 252, 7
    logs = np.log1p(port.to_numpy())
    paths = np.cumsum(rng.choice(logs, (n, days)), axis=1)[:, k - 1::k]
    ends = np.sort(rng.choice(logs, (40_000, days)).sum(axis=1))
    cut = ends[int(len(ends) * .05)]
    x0, x1, y0, s = 60, 930, 395, 400
    xs = np.linspace(x0, x1, paths.shape[1] + 1)
    rank = paths[:, -1].argsort().argsort() / (n - 1)
    faint, bright, pulses = [], [], []
    for i in np.argsort(-np.abs(rank - .5))[::-1]:
        d = line(xs, np.r_[y0, y0 - paths[i] * s])
        col = RED if paths[i, -1] < cut else mix(rank[i])
        faint.append(f'<path d="{d}" stroke="{col}"/>')
        bright.append(f'<path class="d" pathLength="100" d="{d}" stroke="{col}" style="animation-delay:{rank[i] * .5:.2f}s"/>')
        if i % 8 == 0:
            pulses.append(f'<path class="p" pathLength="100" d="{d}" stroke="{WHITE}" stroke-width="2.6" '
                          f'style="animation-duration:{6 + i % 5}s;animation-delay:{2.6 + i % 13 * .45:.2f}s"/>')
    count, edges = np.histogram(ends, bins=np.arange(-.72, .9, .035))
    bars = []
    for c, a, b in zip(count, edges, edges[1:]):
        if c > 8:
            mid = (a + b) / 2
            col = RED if mid < cut else mix((ends < mid).mean())
            bars.append(f'<rect class="g" x="{x1 + 14}" y="{y0 - b * s + 1:.1f}" width="{c / count.max() * 190:.1f}" height="{.035 * s - 2:.1f}" rx="2" fill="{col}"/>')
    save('hero', 1200, 600, 'Alberto Dorado. One year of a portfolio, simulated 200 times.',
         f'<g fill="none" stroke-width="1.3" stroke-opacity=".16">{"".join(faint)}</g>'
         f'<g fill="none" stroke-width="1.3" stroke-opacity=".6">{"".join(bright)}</g>{"".join(pulses)}{"".join(bars)}'
         + text('Alberto Dorado', 82, 58, 118, WHITE, 600) + text('Market risk and portfolios', 35, 60, 172, MINT, 400))
    print(f'  worst 5% starts at {np.expm1(cut):.1%}')


def var_2020(port):
    var = R.rolling_var(port, .99, 500)['Filtered historical (FHS)'].loc['2020']
    ret = port.loc[var.index]
    w, h, z, s, step = 1200, 360, 135, 1150, 1200 / len(ret)
    xs = (np.arange(len(ret)) + .5) * step
    d = line(np.r_[0, xs, w], z + np.r_[var.iloc[0], var, var.iloc[-1]] * s)
    bars = ''
    for hit in (False, True):                       # red days go last, on top and wider
        style, wide = (f'class="b" fill="{RED}"', 7) if hit else (f'fill="{MINT}" fill-opacity=".7"', step - 1.6)
        bars += ''.join(f'<rect {style} x="{x - wide / 2:.1f}" y="{z - max(r, 0) * s:.1f}" width="{wide:.1f}" height="{max(abs(r) * s, 1):.1f}"/>'
                        for x, r, h_ in zip(xs, ret, ret < -var) if h_ == hit)
    save('var', w, h, 'Daily returns in 2020 against the 99% VaR of the model',
         f'<path d="{d}V{h}H0Z" fill="{BLUE}" fill-opacity=".16"/>{bars}' + curve(d, BLUE, 3, 1, 0, 9)
         + text('2020', 34, w - 34, h - 30, WHITE, 400, True))


def frontier(px):
    assets = ['SPY', 'QQQ', 'NVDA', 'MSFT', 'GOOGL', 'AMZN', 'META', 'AVGO', 'AMD', 'TSM', 'ASML', 'BTC', 'ETH']
    mu, cov = O.estimate(px[assets].pct_change().iloc[-252:])
    rng = np.random.default_rng(3)
    W = np.vstack([rng.dirichlet(np.full(len(mu), a), 260) for a in (.25, .7)])
    pt = lambda w: (np.sqrt(w @ cov @ w), w @ mu)
    cloud = np.array([pt(w) for w in W])
    targets = np.linspace(O.min_variance(cov) @ mu, mu.max() * .97, 26)
    front = np.array([pt(O.target_return(mu, cov, t)) for t in targets])[1:]
    eq, best = pt(np.full(len(mu), 1 / len(mu))), pt(O.max_sharpe(mu, cov, max_weight=.25))
    allp = np.vstack([cloud, front])
    right = np.quantile(cloud[:, 0], .97)
    lo, hi = allp.min(0), np.array([right, allp[allp[:, 0] <= right, 1].max()])
    X = lambda v: 45 + (v - lo[0]) / (hi[0] - lo[0]) * 520
    Y = lambda v: 270 - (v - lo[1]) / (hi[1] - lo[1]) * 235
    sh = cloud[:, 1] / cloud[:, 0]
    rk = sh.argsort().argsort() / len(sh)
    dots = ''.join(f'<circle cx="{X(v):.0f}" cy="{Y(m):.0f}" r="3" fill="{mix(q)}" fill-opacity=".6"/>' for (v, m), q in zip(cloud, rk))
    mark = lambda p, c: f'<circle cx="{X(p[0]):.0f}" cy="{Y(p[1]):.0f}" r="9" fill="{c}" stroke="#0A2230" stroke-width="3"/>'
    save('frontier', 600, 300, 'Random portfolios and the efficient frontier',
         dots + curve(line(X(front[:, 0]), Y(front[:, 1])), WHITE, 3, .85, 0, 5) + mark(best, RED) + mark(eq, WHITE))


def rotation_project():
    spec = importlib.util.spec_from_file_location('mom', QP / '01-momentum-rotation' / 'run.py')
    mom = importlib.util.module_from_spec(spec); spec.loader.exec_module(mom)
    return mom


def autopilot(px):
    """The rotation strategy that Autopilot tests, with the settings that were best up to 2023."""
    mom = rotation_project()
    train = mom.grid(px, mom.TRAIN_START, mom.TRAIN_END)
    best, every = train.loc[train.sharpe.idxmax()], mom.UNIVERSES['equities + crypto']
    runs = {'rotation': lambda a: mom.run(px, best, a).equity,
            'hold all': lambda a: mom.simulate(px, every, 0, 0, False, a).equity,
            'S&P 500': lambda a: mom.simulate(px, ['SPY'], 0, 0, False, a).equity}
    w, h, start, split = 1200, 400, pd.Timestamp('2021-01-01'), pd.Timestamp(mom.TEST_START)
    eq = pd.DataFrame({k: f('2021-01-01') for k, f in runs.items()}).dropna()
    for k, f in runs.items():
        print(f'  {k} since 2024: {f(mom.TEST_START).iloc[-1] - 1:+.0%}')
    logs = np.log(eq / eq.iloc[0]).iloc[::5]
    lo, hi = logs.min().min(), logs.max().max()
    X = lambda d: (d - start) / (eq.index[-1] - start) * w
    Y = lambda v: h - 35 - (v - lo) / (hi - lo) * (h - 75)
    cut = X(split)
    body = (f'<rect x="{cut:.0f}" width="{w - cut:.0f}" height="{h}" fill="{BLUE}" fill-opacity=".14"/>'
            f'<path d="M{cut:.0f} 0V{h}" stroke="{WHITE}" stroke-opacity=".6" stroke-width="2.5" stroke-dasharray="9 8"/>')
    for i, (k, c) in enumerate([('S&P 500', BLUE), ('hold all', VIOLET), ('rotation', MINT)]):
        body += curve(line(X(logs.index), Y(logs[k])), c, 3.6, 1, i * .33, 9)
    save('autopilot', w, h, 'A strategy against buying and holding, before and after 2024',
         body + text('Autopilot', 58, 42, 80, WHITE, 600))


def momentum(px):
    mom = rotation_project()
    a = mom.grid(px, mom.TRAIN_START, mom.TRAIN_END).sharpe.rank()
    b = mom.grid(px, mom.TEST_START).sharpe.rank()
    print(f'  momentum rank correlation {a.corr(b):.2f}')
    Y = lambda r: 280 - (r - 1) / (len(a) - 1) * 260
    out = []
    for i, (p, q) in enumerate(zip(a, b)):
        d = f'M40 {Y(p):.0f}C280 {Y(p):.0f} 320 {Y(q):.0f} 560 {Y(q):.0f}'
        top = p > len(a) - 5
        col = RED if top else mix((p - 1) / (len(a) - 1))
        out.append((top, curve(d, col, 3.2 if top else 1.6, 1 if top else .5, (i * .37) % 1 if top or i % 5 == 0 else None, 5)))
    save('momentum', 600, 300, 'Rank of 48 momentum settings before and after 2024', ''.join(s for _, s in sorted(out, key=lambda t: t[0])))


def betas(px):
    spy, names = px.SPY.pct_change(), ['MSFT', 'GOOGL', 'NVDA', 'AMD']
    cols = [VIOLET, BLUE, MINT, RED]
    Y = lambda v: 285 - (v - .5) / 3.1 * 270
    out = f'<path d="M0 {Y(1):.0f}H600" stroke="{WHITE}" stroke-opacity=".3" stroke-dasharray="5 7"/>'
    for i, (n, c) in enumerate(zip(names, cols)):
        b = F.rolling_beta(px[n].pct_change(), spy, 252).loc['2015':].iloc[::14]
        out += curve(line(np.linspace(0, 600, len(b)), Y(b)), c, 3, 1, i * .27, 8)
        if n == 'AMD':
            print(f'  AMD beta {b.min():.1f} to {b.max():.1f}')
    save('betas', 600, 300, 'One-year beta of MSFT, GOOGL, NVDA and AMD since 2015', out)


def options():
    S = np.linspace(600, 830, 60)
    out = ''
    for i, T in enumerate(np.geomspace(1.2, .002, 14)):
        v = OP.bs_price(S, 715, T, .04, .139, .013)
        out += curve(line((S - 600) / 230 * 600, 275 - v / 150 * 250), mix(i / 13), 2.2, .9, (i * .31) % 1 if i % 2 else None, 6)
    save('options', 600, 300, 'Price of a call option as expiry gets closer', out)


def main():
    px = load_prices()
    w = pd.Series({'SPY': .5, 'QQQ': .3, 'SMH': .2})
    port = px[w.index].pct_change().dropna() @ w
    hero(port); var_2020(port); frontier(px); momentum(px); betas(px); options(); autopilot(px)


if __name__ == '__main__':
    main()
