from pathlib import Path
from math import sin, cos, pi

OUT = Path('public/art')

def write(name, w, h, content):
    (OUT / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{content}</svg>', encoding='utf-8')

def flower(x, y, r, color):
    petals = ''.join(f'<ellipse cx="{x}" cy="{y-r*.52}" rx="{r*.23}" ry="{r*.48}" transform="rotate({a} {x} {y})" fill="{color}" stroke="#c3975c" stroke-width=".65"/>' for a in range(0,360,45))
    return petals + f'<circle cx="{x}" cy="{y}" r="{r*.22}" fill="#e4b35e" stroke="#a56a40" stroke-width=".7"/>'

def paisley():
    return '''<path d="M0 0 C38 9 88 33 93 75 C98 114 64 133 41 116 C14 95 45 68 59 82 C36 49 5 36 0 0Z" fill="#df9b9e" stroke="#a87548" stroke-width="2"/>
    <path d="M7 9 C40 20 79 42 83 77 C86 106 62 119 46 106 C32 95 46 80 58 86 C41 58 13 37 7 9Z" fill="#7c9d91" stroke="#e9c78e" stroke-width="2"/>
    <path d="M15 18 Q65 46 69 83 Q70 100 53 100" fill="none" stroke="#f5daa0" stroke-width="2" stroke-dasharray="2 4"/>'''

def corner(x,y,sx,sy,scale):
    parts=[f'<g transform="translate({x} {y}) scale({sx*scale} {sy*scale})">']
    for a in (0,22,45,68,90):
        parts.append(f'<g transform="rotate({a}) translate(25 0) scale(.75)">{paisley()}</g>')
    for a in range(0,91,9):
        x1,y1=140*cos(a*pi/180),140*sin(a*pi/180)
        parts.append(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="2" fill="#bd8d51"/>')
    parts.append(flower(28,28,20,'#d791a1'))
    parts.append('</g>')
    return ''.join(parts)

def opening(w,h,name):
    defs='''<defs><radialGradient id="paper"><stop stop-color="#fff7e5"/><stop offset=".65" stop-color="#f7e6ce"/><stop offset="1" stop-color="#e7cbb8"/></radialGradient>
    <pattern id="dots" width="34" height="34" patternUnits="userSpaceOnUse"><path d="M17 13l3 4-3 4-3-4Z" fill="#b68558" opacity=".22"/></pattern></defs>'''
    s=[defs,f'<rect width="{w}" height="{h}" fill="url(#paper)"/><rect width="{w}" height="{h}" fill="url(#dots)"/>']
    k=.95 if w<600 else 1.65
    for x,y,sx,sy in [(0,0,1,1),(w,0,-1,1),(0,h,1,-1),(w,h,-1,-1)]:
        s.append(corner(x,y,sx,sy,k))
    s.append(f'<rect x="10" y="10" width="{w-20}" height="{h-20}" rx="8" fill="none" stroke="#b88b59" stroke-width="1.5"/><rect x="17" y="17" width="{w-34}" height="{h-34}" rx="8" fill="none" stroke="#c29a67" stroke-dasharray="2 5"/>')
    for x in (w*.26,w*.74):
        s.append(flower(x,27,8,'#c18a96'))
        s.append(flower(x,h-27,8,'#83a49a'))
    write(name,w,h,''.join(s))

opening(1600,1000,'opening-royal.svg')
opening(420,900,'opening-royal-mobile.svg')
write('opening-corner.svg',180,180,corner(0,0,1,1,1))

# A miniature painting of a wedding procession, with individually dressed figures.
defs='''<defs>
<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#476d78"/><stop offset=".65" stop-color="#d29b75"/><stop offset="1" stop-color="#e7b26e"/></linearGradient>
<linearGradient id="gold" x2=".8" y2="1"><stop stop-color="#fff0b6"/><stop offset=".45" stop-color="#e4af56"/><stop offset="1" stop-color="#a86a36"/></linearGradient>
<pattern id="brocade" width="12" height="12" patternUnits="userSpaceOnUse"><path d="M6 2l3 4-3 4-3-4Z" fill="none" stroke="#f5cf80" stroke-width=".9"/></pattern>
</defs>'''
s=[defs,'<rect x="8" y="8" width="584" height="334" rx="20" fill="url(#sky)" stroke="url(#gold)" stroke-width="3"/>',
   '<circle cx="442" cy="73" r="30" fill="#f8d391" opacity=".9"/>',
   '<path d="M12 224 Q94 184 178 209 Q302 169 410 200 Q505 177 588 213 V336 H12Z" fill="#9b795f"/>']
for x,w,top in [(25,40,126),(67,40,111),(110,35,143),(477,38,119),(519,42,99),(563,23,139)]:
    s.append(f'<path d="M{x} 218 V{top} h{w} V218Z" fill="#c88f67" stroke="#765346" stroke-width="1.4"/><path d="M{x-4} {top} Q{x+w/2} {top-29} {x+w+4} {top}Z" fill="url(#gold)" stroke="#94603b"/><path d="M{x+w/2} {top-14} v-12" stroke="#f0ca83" stroke-width="2"/>')
    for yy in range(top+13,207,19):
        s.append(f'<path d="M{x+8} {yy+10} v-6 q5 -9 10 0 v6Z" fill="#70554c" stroke="#edc489"/>')
s.append('<path d="M12 279 Q200 257 360 274 Q485 255 588 279 V336 H12Z" fill="#b28b65"/><path d="M17 308 Q300 286 584 309 M22 323 Q300 302 580 322" fill="none" stroke="#e2b67b" stroke-width="1.5"/>')

def person(x,y,scale,cloth,turban,drum=False):
    a=[f'<g transform="translate({x} {y}) scale({scale})" stroke="#684635" stroke-width="1.4" stroke-linejoin="round">',
       '<path d="M-10 49l-3 26 7 1 6-24 7 23 8-1-5-26Z" fill="#ecd2a1"/>',
       '<path d="M-14 75q-6 4-5 7h15l2-6M5 76l1 6h14q0-5-7-8" fill="#754331"/>',
       f'<path d="M-12 14 Q0 8 12 14 L17 52 Q0 59-17 52Z" fill="{cloth}"/><path d="M-12 17 L-21 38 -13 42 M12 17 L22 34 16 39" fill="none" stroke="{cloth}" stroke-width="9"/>',
       '<path d="M-13 47q13 5 26 0 M0 17v33" fill="none" stroke="#f0c574" stroke-width="2"/>',
       '<path d="M-11 16 Q0 10 11 16 L15 49 Q0 55-15 49Z" fill="url(#brocade)" stroke="none" opacity=".62"/>',
       '<path d="M-9 15 Q-1 28 12 34 L14 40 Q-1 32-12 20Z" fill="#e4ab57" stroke="#f5d593" stroke-width=".8"/>',
       '<path d="M-13 50q13 5 26 0 M-10 55l-4 15 M8 55l5 13" fill="none" stroke="#e4b77a" stroke-width="1.5"/>',
       '<ellipse cy="2" rx="10" ry="13" fill="#b97e57"/><path d="M3 2h3 M2 8q3 2 5 0 M8 3l2 3-3 1" fill="none" stroke="#674238"/><circle cx="-8" cy="8" r="2" fill="#e5b664"/>',
       f'<path d="M-12 -3 Q-15 -15 0 -16 Q15 -16 13 -3 Q0 -8-12 -3Z" fill="{turban}"/><path d="M-10 -9 Q0 -4 11 -10 M-7 -13 Q2 -8 10 -12" fill="none" stroke="#f5ca80"/>']
    if drum:
        a.append('<path d="M-10 18L15 43" stroke="#eac177" stroke-width="3"/><g transform="rotate(-14 0 38)"><rect x="-20" y="28" width="40" height="21" rx="8" fill="#a64c3d"/><ellipse cx="-19" cy="38.5" rx="5" ry="11" fill="#efd0a0"/><ellipse cx="19" cy="38.5" rx="5" ry="11" fill="#d4a779"/><path d="M-15 29l7 19 8-19 8 19 8-19" fill="none" stroke="#f1c67e"/></g>')
    return ''.join(a)+'</g>'

# Gold festoons and pennants over the distant palace.
for left,right in [(20,160),(160,300),(300,440),(440,580)]:
    s.append(f'<path d="M{left} 35 Q{(left+right)/2} 78 {right} 35" fill="none" stroke="#efc478" stroke-width="2"/>')
    for j in range(1,8):
        t=j/8
        x=left+(right-left)*t
        y=35+86*t*(1-t)
        s.append(f'<path d="M{x:.1f} {y:.1f}l-4 9 4 5 4-5Z" fill="{["#d97e66","#eab75e","#77a391"][j%3]}" stroke="#f2cb88" stroke-width=".8"/>')

# Musicians and attendants in the middle distance.
for x,y,sc,c,t,d in [(72,196,.82,'#258478','#c85446',True),(113,190,.92,'#bc5364','#d59b3c',False),(153,195,.9,'#a65d39','#b44f69',True),(195,187,1,'#377f83','#d98b3d',False)]:
    s.append(person(x,y,sc,c,t,d))
# Decorated horse, saddle and flowing tail.
s.append('''<g stroke="#61483b" stroke-width="2" stroke-linejoin="round">
<path d="M244 210 Q224 199 219 223 Q217 241 209 246 Q229 242 232 220 L248 224" fill="#664537"/>
<path d="M245 217 Q251 194 283 195 Q310 194 329 201 L341 168 353 152 365 158 372 181 360 187 349 180 344 211 Q338 228 321 234 L266 238 Q243 235 245 217Z" fill="#ead2ae"/>
<path d="M256 232l-2 28-9 17 8 3 14-17 7-26 M285 236l4 25-8 15 8 3 13-17-2-29 M315 231l8 24 12 16 8-3-10-20-4-24" fill="#d3b38e"/>
<path d="M245 277l10 3-1 5-13-2Z M281 276l9 2-2 6-12-2Z M334 270l9-3 4 6-11 4Z" fill="#6e4d3a"/>
<path d="M333 201 Q330 174 346 157 L355 151 350 168 341 202Z" fill="#74533e"/>
<path d="M353 154l-1-11 7 10 M362 156l5-10 2 13" fill="#d6b38a"/>
<circle cx="361" cy="166" r="2.4" fill="#47372e"/>
<path d="M346 171l23 7 M350 158l-7 27 M342 183l18 3" fill="none" stroke="#b38243" stroke-width="3"/>
<path d="M252 205 Q280 191 319 203 L314 225 Q282 238 251 224Z" fill="#9b3757" stroke="#e8bd70" stroke-width="3"/>
<path d="M255 206 Q280 196 315 205 L309 221 Q280 231 256 220Z" fill="url(#brocade)"/>
<path d="M267 221v10m10-8v12m10-11v11m10-12v9" stroke="#e8b65f"/>
</g>''')
# Groom seated on the saddle, with sherwani, turban and sehra.
s.append('''<g stroke="#684634" stroke-width="1.6" stroke-linejoin="round">
<path d="M282 165 Q291 159 303 164 L310 193 300 211 282 211 276 190Z" fill="#f2d49c"/>
<path d="M282 169l-9 23 15 8 4-6-10-8 7-15 M304 169l9 17 20-3 2 5-24 7-12-17" fill="#e7bb82"/>
<path d="M284 203l19 2 9 15-7 10-6-3 3-8-19-7Z" fill="#f4d9aa"/>
<ellipse cx="295" cy="151" rx="10" ry="13" fill="#bd845c"/>
<path d="M282 147 Q278 133 291 130 Q305 128 310 142 L306 148 Q295 141 282 147Z" fill="#a63f4d" stroke="#e7b96c" stroke-width="2"/>
<path d="M283 140l23-5 M286 144l22-6 M294 131l3-8 4 7" fill="none" stroke="#f5d28b" stroke-width="2"/>
<path d="M299 144l2 17m3-17 2 17m3-17 1 15" stroke="#f1c775" stroke-width="1.5" stroke-dasharray="2 2"/>
</g>''')
for x,y,sc,c,t,d in [(386,198,1.05,'#b94d54','#d99b44',False),(432,196,.98,'#398077','#a93b59',True),(477,199,1.03,'#c37b3c','#a9424e',False),(526,202,.98,'#96456a','#d9993e',True)]:
    s.append(person(x,y,sc,c,t,d))
for x in range(31,580,19):
    s.append(f'<circle cx="{x}" cy="{317+3*sin(x):.1f}" r="2.4" fill="#e9b664"/>')
for x,y in [(22,23),(578,23),(22,325),(578,325)]:
    s.append(flower(x,y,10,'#d88a80'))
write('event-4.svg',600,350,''.join(s))
