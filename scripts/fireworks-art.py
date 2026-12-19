"""Create the character-free Var Nikaasi illustration."""
from pathlib import Path
from math import cos, sin, pi
from random import Random

rng = Random(17)
parts = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 350">
<defs>
 <radialGradient id="sky" cx=".52" cy=".7" r=".85"><stop stop-color="#734568"/><stop offset=".55" stop-color="#352c55"/><stop offset="1" stop-color="#17263c"/></radialGradient>
 <linearGradient id="stone" x2="0" y2="1"><stop stop-color="#d79958"/><stop offset=".35" stop-color="#a85d48"/><stop offset="1" stop-color="#64384d"/></linearGradient>
 <linearGradient id="trim" x2="1" y2="1"><stop stop-color="#ffdf92"/><stop offset=".5" stop-color="#b87a36"/><stop offset="1" stop-color="#f4c776"/></linearGradient>
 <pattern id="jali" width="10" height="14" patternUnits="userSpaceOnUse"><path d="M5 0 10 7 5 14 0 7Z" fill="none" stroke="#e5ad68" stroke-width=".7"/></pattern>
 <g id="arch"><path d="M0 66V27Q0 15 10 11Q13 3 22 0Q31 3 34 11Q44 15 44 27V66Z" fill="#463349" stroke="#f0b86f" stroke-width="2"/>
 <path d="M5 64V28Q5 19 14 15Q16 8 22 6Q28 8 30 15Q39 19 39 28V64Z" fill="url(#jali)" opacity=".8"/>
 <path d="M-3 66H47M-3 70H47" stroke="#f3bf75" stroke-width="2"/></g>
 <g id="dome"><path d="M-30 0Q-34-15-17-25Q-8-30 0-42Q8-30 17-25Q34-15 30 0Z" fill="url(#stone)" stroke="#f3c479" stroke-width="2"/>
 <path d="M-20-1Q-23-17 0-39Q23-17 20-1M0-39V0" fill="none" stroke="#f1bc72" stroke-width="1"/>
 <path d="M-35 1H35M-32 5H32M0-42V-49" stroke="#f3c479" stroke-width="2"/><circle cy="-50" r="2.5" fill="#ffdb8a"/></g>
 <g id="flower" fill="#e8a95e" stroke="#f9d393" stroke-width=".5">
''']
for i in range(8):
    parts.append(f'<ellipse cy="-5" rx="2.6" ry="4.5" transform="rotate({i*45})"/>')
parts.append('<circle r="3" fill="#9c5037"/></g></defs><path fill="url(#sky)" d="M0 0H600V350H0Z"/>')
for _ in range(130):
    x, y, r = rng.uniform(7, 593), rng.uniform(8, 235), rng.uniform(.35, 1.2)
    parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#f9d795" opacity="{rng.uniform(.25,.75):.2f}"/>')
for x, y, radius, color in [(123, 91, 48, '#f7a6a0'), (292, 55, 38, '#f5d186'), (459, 81, 57, '#a8d6d0'), (533, 145, 25, '#e4a4d3'), (215, 130, 24, '#b9a4ee')]:
    parts.append(f'<g transform="translate({x} {y})" stroke="{color}" fill="none" stroke-linecap="round">')
    for j in range(36):
        a = j * 2 * pi / 36
        r = radius * rng.uniform(.8, 1.05)
        x1, y1 = cos(a)*r*.24, sin(a)*r*.24
        x2, y2 = cos(a)*r*.68, sin(a)*r*.68
        x3, y3 = cos(a)*r, sin(a)*r + 4
        parts.append(f'<path d="M{x1:.1f} {y1:.1f} Q{x2:.1f} {y2:.1f} {x3:.1f} {y3:.1f}" stroke-width="1.3" opacity=".85"/><circle cx="{x3:.1f}" cy="{y3:.1f}" r="1.6" fill="{color}" stroke="none"/>')
    parts.append('</g>')
parts.append('''<path d="M0 252Q80 222 155 243T300 240T445 240T600 234V350H0Z" fill="#49435a"/>
<path d="M12 276H588V341H12Z" fill="url(#stone)" stroke="#e8b370" stroke-width="2"/>
<path d="M12 272H588V281H12Z M5 330H595V337H5Z" fill="url(#trim)"/>
<path d="M213 223H387V331H213Z" fill="url(#stone)" stroke="#e7ad6a" stroke-width="2"/>
<path d="M205 218H395V225H205Z M210 229H390V234H210Z" fill="url(#trim)"/>
<use href="#dome" transform="translate(300 215) scale(1.35)"/>
<use href="#arch" transform="translate(274 241) scale(1.18 1.25)"/>
<use href="#arch" transform="translate(224 249) scale(.84 1.02)"/>
<use href="#arch" transform="translate(339 249) scale(.84 1.02)"/>''')
for x in [30, 80, 130, 163, 397, 430, 480, 530]:
    parts.append(f'<use href="#arch" transform="translate({x} 285) scale(.74 .63)"/>')
for x in [52, 169, 431, 548]:
    parts.append(f'<path d="M{x-20} 248H{x+20}V277H{x-20}Z" fill="url(#stone)" stroke="#edb16d" stroke-width="1.5"/><use href="#dome" transform="translate({x} 246) scale(.73)"/>')
parts.append('<path d="M0 341Q80 330 150 343T300 343T450 343T600 341V350H0Z" fill="#314b46"/>')
for x in range(3, 600, 12):
    y = rng.uniform(337, 351)
    parts.append(f'<use href="#flower" transform="translate({x} {y:.1f}) scale({rng.uniform(.45,.85):.2f})"/>')
parts.append('<rect x="5" y="5" width="590" height="340" rx="7" fill="none" stroke="#e5b570" stroke-width="1.3"/></svg>')
Path('public/art/var-nikaasi-fireworks.svg').write_text(''.join(parts), encoding='utf-8')
