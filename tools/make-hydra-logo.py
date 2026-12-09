# Detailed Ultima hydra: three dragon heads on one U-shaped body
# Detailed Ultima hydra emblem
# Generates branding/ultima-hydra-detailed.svg, the five-headed Ultima hydra.
# Run: python3 tools/make-hydra-logo.py  (writes hydra-detailed.svg in the current folder)
HEAD = '''
<g class="h">
  <path class="horn" d="M-2 -30 C-18 -46 -40 -56 -62 -54 C-42 -46 -24 -36 -10 -22 Z"/>
  <path class="horn" d="M12 -35 C2 -58 -14 -74 -34 -82 C-18 -66 -6 -50 0 -32 Z"/>
  <path class="frill" d="M-18 -4 L-48 -14 L-22 6 Z M-16 10 L-46 16 L-14 20 Z M-8 18 L-30 34 L0 22 Z"/>
  <path class="beard" d="M22 17 C27 28 22 38 12 44 C16 34 15 26 12 18 Z"/>
  <path class="skull" d="M-20 16 C-30 -6 -16 -32 8 -36 C22 -38 34 -34 46 -30 L74 -24 C83 -22 85 -15 78 -12 L72 -10 L42 -3 L70 6 C77 8 75 15 66 15 L14 18 C-4 24 -16 22 -20 16 Z"/>
  <path class="scales" d="M-20 16 C-30 -6 -16 -32 8 -36 C22 -38 34 -34 46 -30 L74 -24 C83 -22 85 -15 78 -12 L72 -10 L42 -3 L70 6 C77 8 75 15 66 15 L14 18 C-4 24 -16 22 -20 16 Z"/>
  <path class="shine" d="M-14 -12 C-8 -26 6 -33 22 -33 C40 -32 58 -27 72 -22 C52 -24 30 -25 12 -20 C2 -17 -8 -14 -14 -12 Z"/>
  <path class="horn" d="M18 -33 L34 -50 L34 -31 Z"/>
  <path class="fang" d="M44 -4 L47 4 L50 -5 L53 3 L56 -6 L59 2 L62 -7 L65 0 L69 -9 Z"/>
  <path class="fang" d="M46 3 L49 -4 L52 5 L55 -2 L58 7 L61 0 L64 9 L67 2 L68 8 Z"/>
  <path class="mouth" d="M42 -3 L72 -10 M42 -3 L70 6"/>
  <ellipse class="eyeglow" cx="24" cy="-20" rx="13" ry="9"/>
  <path class="eye" d="M15 -19 C19 -25 29 -26 33 -20 C29 -15 19 -14 15 -19 Z"/>
  <ellipse class="pupil" cx="25" cy="-20" rx="1.6" ry="4.2"/>
  <path class="brow" d="M10 -27 C18 -32 30 -31 38 -25"/>
  <path class="nostril" d="M68 -20 C71 -22 74 -21 75 -19 C72 -18 70 -18 68 -20 Z"/>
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
  ("M100 196", 0, (100,190,-32,True,1.25)),
  ("M256 470 C246 380 270 260 250 144", 44, (250,136,-68,False,1.35)),
  ("M412 196", 0, (412,190,-32,False,1.25)),
]
body_old = "M140 250 C112 330 150 420 228 446 C246 452 266 452 284 446 C362 420 400 330 372 250"

body = "M100 196 C92 252 112 300 126 342 C142 410 182 456 230 466 C248 470 264 470 282 466 C330 456 370 410 386 342 C400 300 420 252 412 196"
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
    .fang{{fill:#fff;stroke:#0b1030;stroke-width:1.2;stroke-linejoin:round}}
    .mouth{{fill:none;stroke:#0b1030;stroke-width:3;stroke-linecap:round}}
    .eyeglow{{fill:url(#hy-glow)}}
    .eye{{fill:url(#hy-eye);stroke:#0b1030;stroke-width:1.5}}
    .pupil{{fill:#0b1030}}
    .brow{{fill:none;stroke:#0b1030;stroke-width:3.5;stroke-linecap:round}}
    .nostril{{fill:#0b1030}}
    .frill{{fill:#a5b4fc;stroke:#0b1030;stroke-width:3;stroke-linejoin:round}}
    .beard{{fill:#c7d2fe;stroke:#0b1030;stroke-width:3;stroke-linejoin:round}}
  </style>
  {HEAD.replace('<g class="h">','<g id="hd">')}
</defs>
{neck(necks[1][0],necks[1][1])}
<path d="{body}" class="neck-o" stroke-width="54"/>
<path d="{body}" class="neck" stroke-width="46"/>
<path d="{body}" class="neck-s" stroke-width="46"/>
<path d="{body}" class="belly" stroke-width="14"/>
{''.join(head(*h) for _,_,h in necks)}
</svg>'''
open('hydra-detailed.svg','w').write(svg)
