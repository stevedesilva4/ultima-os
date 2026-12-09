# Detailed Ultima hydra emblem
# Generates branding/ultima-hydra-detailed.svg, the five-headed Ultima hydra.
# Run: python3 tools/make-hydra-logo.py  (writes hydra-detailed.svg in the current folder)
HEAD = '''
<g class="h">
  <path class="horn" d="M-4 -28 L-28 -50 L6 -33 Z"/>
  <path class="horn" d="M8 -33 L0 -58 L22 -35 Z"/>
  <path class="horn" d="M-14 -14 L-34 -20 L-13 -6 Z"/>
  <path class="skull" d="M-18 14 C-26 -6 -14 -30 10 -34 C26 -36 46 -30 62 -22 C70 -18 69 -12 61 -10 L32 -2 L58 8 C64 11 60 17 52 17 L12 18 C-4 22 -14 20 -18 14 Z"/>
  <path class="scales" d="M-18 14 C-26 -6 -14 -30 10 -34 C26 -36 46 -30 62 -22 C70 -18 69 -12 61 -10 L32 -2 L58 8 C64 11 60 17 52 17 L12 18 C-4 22 -14 20 -18 14 Z"/>
  <path class="shine" d="M-14 -10 C-10 -24 4 -32 20 -31 C34 -30 48 -25 58 -20 C40 -22 20 -24 4 -18 C-4 -15 -10 -12 -14 -10 Z"/>
  <path class="fang" d="M40 -10 L45 2 L50 -12 Z"/>
  <path class="fang" d="M26 -5 L29 4 L33 -6 Z"/>
  <path class="fang" d="M36 12 L41 2 L46 12 Z"/>
  <path class="mouth" d="M32 -2 L58 8"/>
  <ellipse class="eyeglow" cx="20" cy="-18" rx="11" ry="8"/>
  <ellipse class="eye" cx="20" cy="-18" rx="6.5" ry="4.5"/>
  <ellipse class="pupil" cx="21" cy="-18" rx="1.6" ry="4"/>
  <path class="brow" d="M8 -26 C16 -29 26 -27 32 -22"/>
  <circle class="nostril" cx="58" cy="-17" r="1.8"/>
</g>'''

def neck(d, w):
    return f'''<path d="{d}" class="neck-o" stroke-width="{w+8}"/>
<path d="{d}" class="neck" stroke-width="{w}"/>
<path d="{d}" class="neck-s" stroke-width="{w}"/>
<path d="{d}" class="belly" stroke-width="{w*0.32}"/>'''

def head(x, y, rot, mirror=False, s=1.0):
    m = ' scale(-1 1)' if mirror else ''
    return f'<use href="#hd" transform="translate({x} {y}){m} rotate({rot}) scale({s})"/>'

necks_old = [
  # (path, width, head)
  ("M150 300 C120 260 96 220 104 168", 34, (104,160,-58,True,0.95)),
  ("M200 400 C178 330 170 240 180 132", 38, (180,124,-72,True,1.05)),
  ("M256 438 C248 360 266 260 256 104", 42, (256,96,-90,False,1.15)),
  ("M312 400 C334 330 342 240 332 132", 38, (332,124,-72,False,1.05)),
  ("M362 300 C392 260 416 220 408 168", 34, (408,160,-58,False,0.95)),
]
necks = [
  ("M118 300 C88 262 66 220 70 178", 28, (70,172,-38,True,0.82)),
  ("M206 466 C164 360 146 240 156 140", 32, (156,132,-58,True,0.9)),
  ("M256 470 C248 370 264 270 256 112", 36, (256,104,-90,False,1.0)),
  ("M306 466 C348 360 366 240 356 140", 32, (356,132,-58,False,0.9)),
  ("M394 300 C424 262 446 220 442 178", 28, (442,172,-38,False,0.82)),
]
body_old = "M140 250 C112 330 150 420 228 446 C246 452 266 452 284 446 C362 420 400 330 372 250"

body = "M70 180 C64 232 96 272 110 322 C124 404 170 456 226 468 C246 472 266 472 286 468 C342 456 388 404 402 322 C416 272 448 232 442 180"
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
<defs>
  <linearGradient id="hy-g" gradientUnits="userSpaceOnUse" x1="60" y1="40" x2="452" y2="470">
    <stop offset="0" stop-color="#3b82f6"/><stop offset=".5" stop-color="#8b5cf6"/><stop offset="1" stop-color="#14b8a6"/>
  </linearGradient>
  <linearGradient id="hy-belly" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#e0e7ff"/><stop offset="1" stop-color="#a5b4fc"/>
  </linearGradient>
  <pattern id="hy-sc" width="10" height="8" patternUnits="userSpaceOnUse">
    <path d="M0 8 A5 5 0 0 1 10 8" fill="none" stroke="#0b1030" stroke-opacity=".16" stroke-width="1.1"/>
    <path d="M-5 4 A5 5 0 0 1 5 4 M5 4 A5 5 0 0 1 15 4" fill="none" stroke="#0b1030" stroke-opacity=".16" stroke-width="1.1"/>
  </pattern>
  <linearGradient id="hy-hg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#60a5fa"/><stop offset="1" stop-color="#7c3aed"/></linearGradient>
  <radialGradient id="hy-eye"><stop offset="0" stop-color="#a7f3d0"/><stop offset="1" stop-color="#22d3ee"/></radialGradient>
  <radialGradient id="hy-glow"><stop offset="0" stop-color="#22d3ee" stop-opacity=".8"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/></radialGradient>
  <style>
    .neck-o{{fill:none;stroke:#0b1030;stroke-linecap:round}}
    .neck{{fill:none;stroke:url(#hy-g);stroke-linecap:round}}
    .neck-s{{fill:none;stroke:url(#hy-sc);stroke-linecap:round}}
    .belly{{fill:none;stroke:url(#hy-belly);stroke-linecap:round;stroke-dasharray:7 3;opacity:.9}}
    .skull{{fill:url(#hy-hg);stroke:#0b1030;stroke-width:4;stroke-linejoin:round}}
    .scales{{fill:url(#hy-sc)}}
    .horn{{fill:#c7d2fe;stroke:#0b1030;stroke-width:3.5;stroke-linejoin:round}}
    .shine{{fill:#fff;opacity:.35}}
    .fang{{fill:#fff;stroke:#0b1030;stroke-width:1.5;stroke-linejoin:round}}
    .mouth{{fill:none;stroke:#0b1030;stroke-width:3;stroke-linecap:round}}
    .eyeglow{{fill:url(#hy-glow)}}
    .eye{{fill:url(#hy-eye);stroke:#0b1030;stroke-width:1.5}}
    .pupil{{fill:#0b1030}}
    .brow{{fill:none;stroke:#0b1030;stroke-width:3.5;stroke-linecap:round}}
    .nostril{{fill:#0b1030}}
  </style>
  {HEAD.replace('<g class="h">','<g id="hd">')}
</defs>
{''.join(neck(p,w) for p,w,_ in necks[1:4])}
<path d="{body}" class="neck-o" stroke-width="44"/>
<path d="{body}" class="neck" stroke-width="36"/>
<path d="{body}" class="neck-s" stroke-width="36"/>
<path d="{body}" class="belly" stroke-width="11"/>
{''.join(head(*h) for _,_,h in necks)}
</svg>'''
open('hydra-detailed.svg','w').write(svg)
