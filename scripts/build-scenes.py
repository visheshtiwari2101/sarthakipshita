"""Build six original ornamental wedding scenes using the supplied botanical artwork.
Run after prepare-art.py. Requires only the Python standard library.
"""
from pathlib import Path
from base64 import b64encode
from math import sin, cos, pi

ROOT = Path('public/art')
G = '#d6a454'
LIGHT = '#f9dc94'
DARK = '#694120'

def image(name, x, y, w, h):
    data = b64encode((ROOT / (name + '.webp')).read_bytes()).decode()
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet" href="data:image/webp;base64,{data}"/>'

def use(name,x,y,s=1,angle=0):
    return f'<use href="#{name}" transform="translate({x:.2f} {y:.2f}) rotate({angle:.2f}) scale({s:.3f})"/>'

def flower_chain(points, scale=.7):
    return ''.join(use('leaf',x,y,scale*1.12,(-35 if i%2 else 35))+
                   use('flower' if i%3 else 'rose',x,y,scale, i*23) for i,(x,y) in enumerate(points))

def chain(x1,y1,x2,y2,drop,n=29):
    return [(x1+(x2-x1)*i/(n-1),y1+(y2-y1)*i/(n-1)+drop*sin(pi*i/(n-1))) for i in range(n)]

def pillar(x):
    out = [f'<g transform="translate({x} 0)" stroke="{DARK}" stroke-width="1.3">']
    out += ['<path d="M-21 92 H21 L17 105 H12 L11 266 19 276 22 280 V292 H-22 V280 L-19 276 -11 266 -12 105 -17 105Z" fill="url(#gold)"/>',
            '<path d="M-8 110 V263 M8 110 V263 M-16 102 H16 M-18 281 H18 M-20 288 H20" fill="none" stroke="#fff0b0" stroke-width="1.5"/>',
            '<path d="M-5 113 H5 V260 H-5Z" fill="url(#jali)"/>']
    for y in range(119,259,15):
        out.append(f'<path d="M0 {y-5} l4 5 -4 5 -4 -5Z" fill="#a45836" stroke="#f5d78a" stroke-width=".6"/>')
    out.append('</g>')
    return ''.join(out)

def lamp(x,y):
    return f'<g transform="translate({x} {y})"><path d="M0 -42 V0" stroke="{G}" stroke-width="1.4" stroke-dasharray="2 2"/><path d="M-10 5 Q0 -8 10 5 L7 15 H-7Z" fill="url(#gold)" stroke="{DARK}"/><ellipse cy="6" rx="7" ry="3" fill="#ffdc76"/><path d="M0 3 Q-5 -2 1 -10 Q6 -3 0 3" fill="#fff0a0"/><path d="M-5 16 L0 22 5 16" fill="{G}"/></g>'

def definitions(bg1,bg2):
    petals = ''.join(f'<ellipse cx="0" cy="-7" rx="3.8" ry="6.2" transform="rotate({i*45})" fill="url(#petal)" stroke="#a9692a" stroke-width=".5"/>' for i in range(8))
    rose = ''.join(f'<ellipse cx="0" cy="-5" rx="5" ry="7" transform="rotate({i*45})" fill="url(#rose)" stroke="#9b394d" stroke-width=".5"/>' for i in range(8))
    return f'''<defs>
    <linearGradient id="gold" x1="0" x2="1" y1="0" y2=".15" gradientUnits="objectBoundingBox"><stop stop-color="#81501f"/><stop offset=".18" stop-color="#d59b42"/><stop offset=".38" stop-color="#ffe5a0"/><stop offset=".52" stop-color="#b9782c"/><stop offset=".75" stop-color="#f6cb73"/><stop offset="1" stop-color="#87501e"/></linearGradient>
    <radialGradient id="wall"><stop stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></radialGradient>
    <radialGradient id="petal" cx=".3" cy=".2"><stop stop-color="#ffe483"/><stop offset=".65" stop-color="#f4a323"/><stop offset="1" stop-color="#bf5714"/></radialGradient>
    <radialGradient id="rose"><stop stop-color="#ffd1a3"/><stop offset=".55" stop-color="#e77875"/><stop offset="1" stop-color="#a33552"/></radialGradient>
    <linearGradient id="leafFill" x2="1" y2="1"><stop stop-color="#b2bc67"/><stop offset=".5" stop-color="#527a43"/><stop offset="1" stop-color="#254f37"/></linearGradient>
    <pattern id="jali" width="12" height="16" patternUnits="userSpaceOnUse"><path d="M6 0 L12 8 6 16 0 8Z M6 3 L9 8 6 13 3 8Z" fill="none" stroke="#e7bb6d" stroke-width=".7"/></pattern>
    <pattern id="wallPattern" width="34" height="36" patternUnits="userSpaceOnUse"><path d="M17 3 Q8 11 17 18 Q26 11 17 3 M17 18 Q8 25 17 33 Q26 25 17 18 M3 18 Q10 10 17 18 Q10 26 3 18 M17 18 Q24 10 31 18 Q24 26 17 18" fill="none" stroke="#e8b76a" stroke-width=".65" opacity=".45"/><circle cx="17" cy="18" r="1.5" fill="#ebc27a"/></pattern>
    <pattern id="grain" width="7" height="9" patternUnits="userSpaceOnUse"><circle cx="1" cy="2" r=".55" fill="#f6d894" opacity=".35"/><circle cx="5" cy="6" r=".45" fill="#482718" opacity=".4"/></pattern>
    <g id="flower">{petals}<circle r="4" fill="#b45c19" stroke="#ffe092" stroke-width="1"/><circle r="1.8" fill="#ffe8a0"/></g>
    <g id="rose">{rose}<circle r="4" fill="#ba4b56"/><path d="M-3 0 Q0 -5 4 0 Q1 5 -3 0" fill="none" stroke="#f8b293"/></g>
    <g id="leaf"><path d="M0 0 Q-14 -17 -3 -27 Q10 -15 0 0 M0 0 Q9 -16 22 -17 Q17 -3 0 0" fill="url(#leafFill)" stroke="#456039" stroke-width=".8"/><path d="M0 0 L-3 -23 M0 0 L18 -14" stroke="#c2bd74" stroke-width=".7" fill="none"/></g>
    </defs>'''

ARCH = 'M72 305 V132 Q72 100 103 96 Q105 66 139 63 Q150 35 185 38 Q210 12 245 23 Q277 3 300 9 Q323 3 355 23 Q390 12 415 38 Q450 35 461 63 Q495 66 497 96 Q528 100 528 132 V305Z'

def palace(bg1,bg2):
    s = [f'<path d="{ARCH}" fill="url(#wall)" stroke="url(#gold)" stroke-width="12"/>',
         f'<path d="{ARCH}" fill="url(#wallPattern)" stroke="{LIGHT}" stroke-width="2"/>',
         '<path d="M88 299 V134 Q88 106 115 105 Q121 78 149 77 Q161 48 192 53 Q220 27 248 36 Q279 19 300 23 Q321 19 352 36 Q380 27 408 53 Q439 48 451 77 Q479 78 485 105 Q512 106 512 134 V299" fill="none" stroke="#e6b963" stroke-width="2" stroke-dasharray="2 4"/>',
         '<path d="M65 292 L535 292 558 315 42 315Z" fill="url(#gold)" stroke="#765022" stroke-width="2"/><path d="M42 315 H558 V323 H42Z" fill="#9e612b" stroke="#e5b75d"/><path d="M57 306 H543 M48 319 H552" stroke="#f8d48c" fill="none"/>']
    for x in range(80,526,22):
        s.append(f'<path d="M{x} 300 l8 5 -8 5 -8 -5Z" fill="#b36e38" stroke="#efd184" stroke-width=".8"/>')
    s.extend([pillar(93),pillar(507)])
    return ''.join(s)

def horse():
    # Painted contours, layered caparison, bridle, mane and rider.
    s = ['''<g stroke="#684427" stroke-linejoin="round" stroke-linecap="round">
    <path d="M147 206 Q124 207 113 237 Q110 252 96 254 Q109 245 104 232 Q108 207 141 193" fill="#613b2b" stroke-width="3"/>
    <path d="M139 193 Q158 173 186 173 Q218 164 250 178 Q276 177 288 162 L301 129 315 105 330 100 344 109 357 121 375 129 376 140 365 145 350 142 339 149 Q328 169 326 185 Q317 213 292 224 L277 238 252 240 230 231 192 230 166 221 144 216Z" fill="url(#coat)" stroke-width="3"/>
    <g stroke="none">
      <path d="M144 199 Q167 172 204 178 Q229 174 253 185 Q232 181 213 190 Q180 190 155 208Z" fill="#fff0bf" opacity=".7"/>
      <path d="M147 207 Q176 218 193 214 Q216 227 247 218 Q275 213 293 197 Q281 225 253 233 Q232 232 211 224 L184 226Z" fill="#946441" opacity=".48"/>
      <path d="M279 194 Q302 171 310 143 Q310 180 300 198 Q290 211 276 218Z" fill="#b38152" opacity=".65"/>
      <path d="M139 193 Q158 173 186 173 Q218 164 250 178 Q276 177 288 162 L301 129 315 105 330 100 344 109 357 121 375 129 376 140 365 145 350 142 339 149 Q328 169 326 185 Q317 213 292 224 L277 238 252 240 230 231 192 230 166 221 144 216Z" fill="url(#grain)" opacity=".65"/>
    </g>
    <g fill="none" stroke="#a87b50" stroke-width="1.1" opacity=".8">
      <path d="M153 194 Q139 201 148 213 M161 191 Q151 199 154 210 M172 218 Q182 223 194 222 M268 219 Q286 214 292 203 M287 193 Q300 182 305 167 M310 179 Q317 166 320 156"/>
      <path d="M138 198 Q115 214 114 239 M135 203 Q119 218 117 240 M130 208 Q113 224 111 243"/>
    </g>
    <path d="M161 215 Q162 231 149 248 L140 275 130 279 127 287 145 287 152 281 167 254 182 232 190 225 M222 228 L228 250 219 272 209 280 210 286 225 286 234 275 245 248 247 232 M286 226 Q291 241 284 253 L279 274 268 282 270 288 285 286 294 277 302 254 305 234 300 219 M310 210 Q321 225 330 230 L340 249 351 250 355 244 346 239 338 220 324 203" fill="url(#coat)" stroke-width="3"/>
    <path d="M128 281 l18 -2 -1 8 -18 1Z M210 280 l16 -2 -1 8 -16 1Z M269 281 l17 -3 -1 8 -16 2Z M340 245 l13 -5 3 6 -7 6 -10 -2Z" fill="#624333"/>
    <path d="M291 162 Q296 119 315 100 L331 98 316 110 Q306 130 307 151 L297 171Z" fill="#76462d"/>
    <path d="M318 103 l-4 -17 9 11 8 -15 2 21" fill="#d7ab76" stroke-width="2"/>
    <path d="M327 106 Q342 109 352 122 L367 130 M339 119 Q344 122 348 121" fill="none" stroke="#593724" stroke-width="2"/>
    <circle cx="340" cy="119" r="2.7" fill="#35261d"/><circle cx="368" cy="136" r="2" fill="#764b33"/>
    <path d="M347 130 Q355 126 362 132 M356 141 Q363 144 370 140 M334 115 Q338 111 345 116" fill="none" stroke="#775138" stroke-width="1.3"/>
    <path d="M337 117 Q341 115 345 118" fill="none" stroke="#f5d39b" stroke-width="1.4"/>
    <path d="M317 105 L340 145 359 137 M329 105 L348 131 373 134 M317 150 Q299 174 278 181" fill="none" stroke="#b17425" stroke-width="4"/>
    <path d="M347 130 Q355 126 362 132 M356 141 Q363 144 370 140 M334 115 Q338 111 345 116" fill="none" stroke="#775138" stroke-width="1.3"/>
    <path d="M337 117 Q341 115 345 118" fill="none" stroke="#f5d39b" stroke-width="1.4"/>
    <path d="M317 105 L340 145 359 137 M329 105 L348 131 373 134" fill="none" stroke="#f4cf75" stroke-width="1.5" stroke-dasharray="2 3"/>
    <path d="M165 179 Q196 160 244 179 L268 182 254 224 Q217 242 170 218Z" fill="#9e264d" stroke="#e8bb65" stroke-width="3"/>
    <path d="M174 184 Q202 174 242 184 L253 188 245 215 Q214 228 177 211Z" fill="url(#jali)" stroke="#f4cb75" stroke-width="2"/>
    <path d="M169 217 Q216 238 255 220" fill="none" stroke="#f5d17e" stroke-width="4" stroke-dasharray="1 4"/>
    <path d="M240 182 Q260 164 275 177 L266 194 246 195Z" fill="url(#gold)"/>
    <path d="M205 170 Q196 149 205 133 L215 112 235 113 Q250 127 247 148 L238 172Z" fill="#24605c" stroke="#e4b15b" stroke-width="2.5"/>
    <path d="M211 125 Q197 143 196 165 L208 181 224 182 227 173 213 166 220 146" fill="#e2af74" stroke-width="2"/>
    <path d="M217 114 Q211 104 215 94 Q220 83 232 88 Q244 93 241 106 L233 117Z" fill="#e1ad76" stroke-width="2"/>
    <path d="M212 94 Q207 86 215 80 Q231 70 243 85 L246 94 233 91 222 98Z" fill="#bd3851" stroke="#f2c573" stroke-width="2"/>
    <path d="M214 85 Q228 92 241 83 M215 89 Q228 95 242 88" fill="none" stroke="#f7d38a"/>
    <path d="M231 98 Q240 96 240 103 L245 106 240 108 Q238 115 232 116 L227 110" fill="#e6b783" stroke-width="1.2"/>
    <path d="M235 101 l4 1 M236 110 q3 2 5 0" fill="none" stroke="#694833" stroke-width="1"/>
    <path d="M220 86 Q215 77 222 67 Q224 78 232 81" fill="#f0cf81" stroke="#a07037" stroke-width="1.2"/>
    <path d="M220 85 Q217 77 222 70" fill="none" stroke="#fff0b1"/>
    <path d="M216 119 Q225 126 238 119 M211 132 Q224 141 242 133 M207 149 Q223 156 239 149 M206 159 Q220 168 238 158" fill="none" stroke="#e7b865" stroke-width="1.6"/>
    <path d="M234 119 Q247 124 256 137 L274 143 273 150 250 146 237 138" fill="#34726c" stroke="#d9a556" stroke-width="2"/>
    <path d="M274 146 Q298 141 325 135" fill="none" stroke="#e8b963" stroke-width="2"/>
    <path d="M222 172 Q241 166 246 176 L236 193 240 208 232 210 225 191 229 181" fill="#8d2649" stroke="#e2af62" stroke-width="2"/>
    </g>''']
    for x,y in [(185,188),(196,186),(208,186),(220,187),(232,190),(243,194),
                (179,206),(190,215),(202,220),(215,222),(228,221),(240,216)]:
        s.append(use('flower',x,y,.24))
    for x,y in [(184,194),(200,199),(218,201),(237,199)]:
        s.append(use('flower',x,y,.37))
    for x,y in [(299,155),(304,144),(309,133),(314,121),(320,112)]:
        s.append(use('flower',x,y,.38))
    return ''.join(s)

def reception():
    s = ['''<g stroke="#9b6329" stroke-width="1.5">
    <path d="M116 114 Q177 145 205 76 L226 75 Q217 143 171 180 Q155 200 153 262 L112 276Z" fill="url(#curtain)"/>
    <path d="M484 114 Q423 145 395 76 L374 75 Q383 143 429 180 Q445 200 447 262 L488 276Z" fill="url(#curtain)"/>
    <path d="M132 118 Q190 151 211 84 M147 130 Q188 162 207 102 M145 163 Q129 212 130 264 M468 118 Q410 151 389 84 M453 130 Q412 162 393 102 M455 163 Q471 212 470 264" fill="none" stroke="#f0ba66" stroke-width="2"/>
    <path d="M119 180 Q139 189 160 176 M481 180 Q461 189 440 176" stroke="#e7b862" stroke-width="6" fill="none"/>
    <path d="M216 248 Q216 219 231 215 Q243 188 300 190 Q357 188 369 215 Q384 219 384 248 L379 268 H221Z" fill="#267061" stroke="url(#gold)" stroke-width="5"/>
    <path d="M230 239 Q245 222 300 225 Q355 222 370 239 V257 H230Z" fill="#4b8068" stroke="#e9bc68" stroke-width="2"/>
    <path d="M220 256 Q300 266 380 256 L377 274 H223Z" fill="url(#gold)"/>
    <path d="M236 274 l-5 12 h9 l7 -12 M364 274 l5 12 h-9 l-7 -12" fill="url(#gold)"/>
    </g>''']
    for x in range(242,360,18):
        s.append(use('flower',x,213+abs(300-x)*.08,.35))
    return ''.join(s)

def sun_wreath():
    s=['<circle cx="300" cy="174" r="146" fill="url(#wall)" stroke="url(#gold)" stroke-width="6"/>',
       '<circle cx="300" cy="174" r="139" fill="url(#wallPattern)" stroke="#f2cc77" stroke-width="1.5"/>',
       '<circle cx="300" cy="174" r="115" fill="none" stroke="#e1aa4a" stroke-width="2" stroke-dasharray="2 4"/>']
    for a in range(0,360,10):
        x=300+132*cos(a*pi/180); y=174+132*sin(a*pi/180)
        s.append(use('flower' if a%20 else 'rose',x,y,.57,a))
    s.append('<path d="M100 308 Q300 274 500 308 L527 322 H73Z" fill="url(#gold)" stroke="#98602a" stroke-width="2"/>')
    for x in range(115,495,18):
        s.append(use('leaf',x,301,.65,(-35 if x%2 else 35)))
        s.append(use('flower',x,300+4*sin(x),.42))
    return ''.join(s)

def music_stage():
    s=['<path d="M65 294 V85 Q300 -6 535 85 V294Z" fill="url(#wall)" stroke="url(#gold)" stroke-width="9"/>',
       '<path d="M75 286 V90 Q300 4 525 90 V286Z" fill="url(#wallPattern)" stroke="#f4cc83" stroke-width="1.5"/>',
       '<path d="M70 95 Q110 140 153 79 L172 71 Q148 145 104 181 L92 281 H68Z M530 95 Q490 140 447 79 L428 71 Q452 145 496 181 L508 281 H532Z" fill="url(#curtain)" stroke="#e4ad61" stroke-width="2"/>',
       '<path d="M70 292 H530 L552 320 H48Z" fill="url(#gold)" stroke="#8f572b" stroke-width="2"/>']
    for x in range(112,500,39):
        y=63+abs(x-300)*.14
        s.append(f'<path d="M{x} 40 V{y+25}" stroke="#e4b266" stroke-dasharray="2 3"/>')
        s.append(f'<circle cx="{x}" cy="{y+25}" r="10" fill="#f8c663" opacity=".18"/><circle cx="{x}" cy="{y+25}" r="5" fill="#ffe6a2" stroke="#e4ad56"/>')
    for x in [85,515]:
        for y in range(100,275,17):
            s.append(use('rose' if y%2 else 'flower',x,y,.55,y))
    return ''.join(s)

def procession_land():
    s=['<path d="M52 279 Q95 239 130 238 Q191 211 254 229 Q370 197 472 235 Q514 243 550 283 L559 317 H41Z" fill="url(#wall)" stroke="url(#gold)" stroke-width="4"/>',
       '<circle cx="389" cy="97" r="39" fill="#e9b96d" opacity=".8"/><circle cx="389" cy="97" r="46" fill="none" stroke="#e6b66c" stroke-width="1.2" stroke-dasharray="2 4"/>']
    for x,w,h in [(58,35,105),(94,42,132),(139,37,98),(426,42,124),(470,41,100),(511,30,115)]:
        y=258-h
        s.append(f'<g stroke="#805b37" stroke-width="1.2"><path d="M{x} 260 V{y} h{w} V260Z" fill="url(#gold)"/><path d="M{x-4} {y} Q{x+w/2} {y-25} {x+w+4} {y}Z" fill="#cc9160"/><path d="M{x+w/2} {y-12} v-10" stroke="#f2cf85" stroke-width="2"/>')
        for yy in range(y+13,250,21):
            s.append(f'<path d="M{x+8} {yy+13} v-8 q6 -10 12 0 v8Z" fill="#7b5543" stroke="#efd298"/>')
        s.append('</g>')
    s.append('<path d="M53 306 Q300 287 547 305 M79 316 Q300 300 524 316" fill="none" stroke="#eac17a" stroke-width="2"/>')
    for x in range(65,550,28):
        s.append(use('flower' if x%3 else 'rose',x,308+5*sin(x),.39))
    return ''.join(s)

def reception_stage():
    s=['<path d="M65 292 V83 Q300 -12 535 83 V292Z" fill="url(#wall)" stroke="url(#gold)" stroke-width="8"/>',
       '<path d="M76 285 V86 Q300 2 524 86 V285Z" fill="url(#wallPattern)" stroke="#eac17c" stroke-width="1.5"/>',
       '<path d="M55 291 H545 L563 318 H37Z" fill="url(#gold)" stroke="#925b29" stroke-width="2"/>',
       '<path d="M45 311 H554" stroke="#ffe0a0" stroke-width="2"/>']
    for x in [84,516]:
        s.append(f'<path d="M{x} 91 V287" stroke="url(#gold)" stroke-width="12"/>')
    return ''.join(s)

def backdrop(i,bg1,bg2):
    if i==1: return sun_wreath()
    if i==2: return music_stage()
    if i==3: return procession_land()
    if i==5: return reception_stage()
    s=palace(bg1,bg2)
    if i==0:
        s += '<path d="M154 117 L185 88 218 88 244 66 273 66 300 43 327 66 356 66 382 88 415 88 446 117Z" fill="url(#gold)" stroke="#915927" stroke-width="2"/>'
        s += '<path d="M173 108 H427 M192 95 H408 M219 81 H381 M251 69 H349" stroke="#fff0ae" stroke-width="2"/>'
        for x in range(177,430,13): s += use('flower',x,116,.37)
    return s

def scene(i):
    colors = [('#ba603a','#68273a'),('#f4b340','#a65b1c'),('#943960','#3d285f'),('#497974','#194744'),('#bc4b39','#68233a'),('#3b7760','#174a43')]
    bg1,bg2=colors[i]
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 350" role="img">',
         definitions(bg1,bg2),
         '<defs><linearGradient id="coat" x2=".8" y2="1"><stop stop-color="#fff0c2"/><stop offset=".46" stop-color="#e5bf86"/><stop offset="1" stop-color="#ad784e"/></linearGradient><linearGradient id="curtain" x2="1" y2=".1"><stop stop-color="#67304b"/><stop offset=".35" stop-color="#c25c6c"/><stop offset=".6" stop-color="#e69a83"/><stop offset="1" stop-color="#853654"/></linearGradient></defs>',
         '<ellipse cx="300" cy="323" rx="260" ry="13" fill="#5a3020" opacity=".2"/>',
         backdrop(i,bg1,bg2)]
    if i==0:
        s += [image('kalash',160,115,280,185)]
    elif i==1:
        s += [image('haldi',142,105,316,192)]
    elif i==2:
        for x in [154,202,250,300,350,398,446]:
            s.append(lamp(x,82+abs(300-x)*.18))
        s += [image('dhol',139,116,323,181)]
    elif i==3:
        s += ['<g transform="translate(-5 -50) scale(1.34)">',horse(),'</g>']
    elif i==4:
        s += [image('fire',178,121,244,181)]
    else:
        s += [reception(),image('flower-spray',65,89,108,170),
              '<g transform="translate(600 0) scale(-1 1)">',image('flower-spray',65,89,108,170),'</g>']
    # Flower festoons frame the scene and keep the central painting unobstructed.
    for x1,x2 in ([(112,202),(202,300),(300,398),(398,488)] if i in (0,4,5) else []):
        s.append(f'<path d="M{x1} 74 Q{(x1+x2)/2} 120 {x2} 74" fill="none" stroke="#c69239" stroke-width="2"/>')
        s.append(flower_chain(chain(x1,74,x2,74,20,12),.52))
    for x in ([106,494] if i in (0,4,5) else []):
        for y in range(111,270,13):
            s.append(use('flower',x,y,.48, y))
        s.append(use('rose',x,273,1.02))
    for x,y,a in [(68,292,-32),(83,287,-10),(99,300,20),(532,292,32),(517,287,10),(501,300,-20)]:
        s.append(use('leaf',x,y,1.12,a))
        s.append(use('rose' if x%2 else 'flower',x,y,.83,a))
    s += ['<path d="M72 305 H528" stroke="#ffe1a0" stroke-width="1.2"/>','</svg>']
    (ROOT / f'event-{i+1}.svg').write_text(''.join(s),encoding='utf-8')

for index in range(6):
    scene(index)
