from pathlib import Path
from math import sin,cos,pi
root=Path('public/art')
petals=''.join(f'<ellipse cy="-8" rx="3.2" ry="6.5" transform="rotate({i*45})" fill="url(#petal)" stroke="#a35c26" stroke-width=".5"/>' for i in range(8))
flowers=f'<defs><radialGradient id="petal"><stop stop-color="#ffe6a0"/><stop offset=".55" stop-color="#f2a83b"/><stop offset="1" stop-color="#be5723"/></radialGradient><g id="f">{petals}<circle r="4" fill="#b25d2a" stroke="#ffe2a0"/><circle r="1.6" fill="#ffe2a0"/></g><g id="l"><path d="M0 0 Q-15 -12 -7 -25 Q6 -18 0 0 M0 0 Q11 -17 19 -17 Q16 -3 0 0" fill="#6f9563" stroke="#bfad64" stroke-width=".8"/><path d="M0 0 L-6 -21 M0 0 L15 -14" stroke="#d7b966" stroke-width=".7"/></g></defs>'
s=['<svg xmlns="http://www.w3.org/2000/svg" width="48" height="180" viewBox="0 0 48 180">',flowers,'<path d="M24 0 C47 30 1 60 24 90 S47 150 24 180" fill="none" stroke="#bd8c42" stroke-width="3"/><path d="M24 0 C47 30 1 60 24 90 S47 150 24 180" fill="none" stroke="#f2cc7c" stroke-width="1"/>']
for y in range(9,180,18):
    x=24+12*sin(y*pi/45)
    s.append(f'<use href="#l" transform="translate({x:.1f} {y+7}) rotate({55 if y%2 else -55}) scale(.55)"/>')
    s.append(f'<use href="#f" transform="translate({x:.1f} {y}) rotate({y*3}) scale({.64 if y%3 else .8})"/>')
s.append('</svg>')
(root/'vine.svg').write_text(''.join(s),encoding='utf-8')
p=['<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96"><g fill="none" stroke="#e4b66a" stroke-width=".8">']
for x,y in [(48,48),(0,0),(96,0),(0,96),(96,96)]:
    p.append(f'<g transform="translate({x} {y})">')
    for a in range(0,360,30):
        p.append(f'<path d="M0 -12 Q-8 -24 0 -35 Q8 -24 0 -12Z" transform="rotate({a})"/>')
    p.append('<circle r="10"/><circle r="5"/></g>')
p.append('</g></svg>')
(root/'textile.svg').write_text(''.join(p),encoding='utf-8')
