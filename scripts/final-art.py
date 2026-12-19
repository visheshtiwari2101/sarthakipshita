from pathlib import Path
from math import sin, cos, pi
import base64

out=Path('public/art')

def save(name,w,h,body):
    (out/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{body}</svg>',encoding='utf-8')

def bloom(x,y,r,col='#d99083'):
    p=[]
    for a in range(0,360,30):
        p.append(f'<ellipse cx="{x}" cy="{y-r*.55}" rx="{r*.2}" ry="{r*.48}" transform="rotate({a} {x} {y})" fill="{col}" stroke="#e3b96f" stroke-width=".7"/>')
    p.append(f'<circle cx="{x}" cy="{y}" r="{r*.29}" fill="#e9b85a" stroke="#975b38" stroke-width=".8"/>')
    return ''.join(p)

def leaf(x,y,a,scale=1):
    return f'<g transform="translate({x} {y}) rotate({a}) scale({scale})"><path d="M0 0 Q-14 -12 0 -31 Q14 -12 0 0Z" fill="#719184" stroke="#c7a66b" stroke-width=".8"/><path d="M0 -2 V-26" stroke="#dbbf83" stroke-width=".7"/></g>'

def spray(x,y,flip=1,scale=1):
    s=[f'<g transform="translate({x} {y}) scale({flip*scale} {scale})">','<path d="M0 0 Q55 -47 124 -79 M24 -20 Q54 -64 53 -91 M57 -40 Q88 -32 109 -43" fill="none" stroke="#ba9057" stroke-width="2"/>']
    for xx,yy,a in [(12,-10,-48),(26,-23,-30),(39,-34,-55),(55,-43,-20),(72,-53,35),(90,-62,50),(109,-71,55),(42,-57,-35),(53,-77,15),(82,-39,90),(99,-42,70)]:
        s.append(leaf(xx,yy,a,.65))
    for xx,yy,r,c in [(18,-14,9,'#d98481'),(52,-87,10,'#f1d5a5'),(76,-54,12,'#d78494'),(123,-79,10,'#e9ae52'),(108,-43,8,'#f0d1a5')]:
        s.append(bloom(xx,yy,r,c))
    return ''.join(s)+'</g>'

# Cover ornaments, designed as a quiet frame around the original monogram.
cover=['<defs><linearGradient id="ribbon" x2="1" y2="1"><stop stop-color="#b96378"/><stop offset=".45" stop-color="#e7ad67"/><stop offset="1" stop-color="#659080"/></linearGradient></defs>']
cover.append('<path d="M0 0H360 Q210 12 0 226Z" fill="url(#ribbon)" opacity=".22"/><path d="M0 14 Q167 7 311 0 M0 35 Q110 14 225 0 M0 202 Q103 47 276 0" fill="none" stroke="#b38554" stroke-width="1.5"/>')
cover.append(spray(0,116,1,1.12))
cover.append('<g transform="translate(42 42) rotate(45)">')
for i in range(7):
    cover.append(f'<path d="M0 0 Q{-8-i*2} -17 0 {-29-i*3} Q{8+i*2} -17 0 0Z" transform="rotate({i*360/7})" fill="none" stroke="#ab7951" stroke-width="1"/>')
cover.append('</g>')
save('cover-ornament.svg',360,226,''.join(cover))

# A continuous, transparent floral border for the venue and closing.
border=['<path d="M0 176 Q180 114 360 170 T720 170 T1080 170 T1440 170" fill="none" stroke="#c5a16a" stroke-width="2"/>']
for x in range(0,1441,120):
    border.append(spray(x,181+10*sin(x/100),1,.82))
    border.append(bloom(x+58,158+10*cos(x/90),12,['#d88a91','#e4ad5c','#e5c8a2'][x//120%3]))
save('floral-border.svg',1440,200,''.join(border))

# Venue frame with a quiet central space for the address.
venue=['<path d="M28 492V190 Q28 58 200 35 Q600 -18 1000 35 Q1172 58 1172 190V492" fill="none" stroke="#d1a970" stroke-width="2" opacity=".6"/>',
       '<path d="M39 485V190 Q39 70 202 47 Q600 0 998 47 Q1161 70 1161 190V485" fill="none" stroke="#e7c18a" stroke-width="1" stroke-dasharray="3 6" opacity=".7"/>']
for x,flip in [(15,1),(1185,-1)]:
    for y,k in [(490,1.5),(362,1.05),(240,.7)]:
        venue.append(spray(x,y,flip,k))
    for y in range(100,465,35):
        venue.append(bloom(x+flip*15,y,9,'#d78c91' if y%2 else '#e8ae5a'))
for x in (135,1065):
    venue.append(f'<path d="M{x} 34v32" stroke="#ddb879" stroke-width="1.5" stroke-dasharray="2 3"/>')
    venue.append(bloom(x,71,12,'#df9995'))
save('venue-frame.svg',1200,520,''.join(venue))
save('venue-spray.svg',210,155,'<g transform="translate(10 150)">'+spray(0,0,1,1.4)+'</g>')

# Printed paper for the unfolding Katha envelope.
paper=['<defs><linearGradient id="p" x2="1" y2="1"><stop stop-color="#f5d59c"/><stop offset=".5" stop-color="#d89856"/><stop offset="1" stop-color="#f2c47c"/></linearGradient></defs>',
       '<rect width="150" height="80" rx="4" fill="url(#p)"/><rect x="5" y="5" width="140" height="70" rx="3" fill="none" stroke="#895632" stroke-width="1.2"/><rect x="9" y="9" width="132" height="62" rx="2" fill="none" stroke="#f9dfab" stroke-dasharray="2 3"/>']
for x in range(18,139,16):
    for y in (19,61):
        paper.append(bloom(x,y,4,'#b65c68' if x%3 else '#759681'))
for x in (35,58,82,106,129):
    paper.append(bloom(x,40,5,'#d18a78'))
save('katha-paper.svg',150,80,''.join(paper))

# A miniature painting of the baraat, with a palace, lights, dancers and a decorated horse.
defs='''<defs>
<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#284f64"/><stop offset=".62" stop-color="#aa6975"/><stop offset="1" stop-color="#efb477"/></linearGradient>
<linearGradient id="gold" x2=".8" y2="1"><stop stop-color="#fff0b5"/><stop offset=".45" stop-color="#e1aa54"/><stop offset="1" stop-color="#9d6039"/></linearGradient>
<linearGradient id="silk" x2="1" y2="1"><stop stop-color="#e28c8c"/><stop offset=".45" stop-color="#a13d64"/><stop offset="1" stop-color="#562a51"/></linearGradient>
<linearGradient id="ivory" x2=".8" y2="1"><stop stop-color="#fff0d1"/><stop offset=".48" stop-color="#e6c49c"/><stop offset="1" stop-color="#ad805d"/></linearGradient>
<linearGradient id="stone" x2="1" y2=".3"><stop stop-color="#a56e56"/><stop offset=".48" stop-color="#e0aa7e"/><stop offset="1" stop-color="#a36f57"/></linearGradient>
<pattern id="brocade" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M5 1l3 4-3 4-3-4Z" fill="none" stroke="#f6d38b" stroke-width=".8"/></pattern>
</defs>'''
s=[defs,'<rect x="5" y="5" width="590" height="340" rx="18" fill="url(#sky)" stroke="url(#gold)" stroke-width="4"/>',
   '<circle cx="460" cy="60" r="29" fill="#f6d49a"/><circle cx="460" cy="60" r="34" fill="none" stroke="#ebbd7b" stroke-dasharray="2 4"/>',
   '<path d="M8 213 Q100 162 190 193 Q300 155 420 189 Q512 160 592 197 V341 H8Z" fill="#866f66"/>']
for x,w,y in [(13,49,122),(62,44,143),(107,49,112),(158,38,144),(408,43,132),(452,55,106),(508,41,129),(550,37,115)]:
    s.append(f'<path d="M{x} 218V{y}h{w}v{218-y}Z" fill="url(#stone)" stroke="#835742" stroke-width="1.3"/><path d="M{x-4} {y} Q{x+w/2} {y-34} {x+w+4} {y}Z" fill="url(#gold)" stroke="#885938"/><path d="M{x+w/2} {y-17}v-11" stroke="#f1c67f" stroke-width="2"/>')
    for yy in range(y+10,204,19):
        for xx in range(x+7,x+w-5,15):
            s.append(f'<path d="M{xx} {yy+12}v-7 q5 -9 10 0v7Z" fill="#654d4d" stroke="#e8b978" stroke-width="1"/>')
for l,r in [(8,152),(152,300),(300,448),(448,592)]:
    s.append(f'<path d="M{l} 19 Q{(l+r)/2} 65 {r} 19" fill="none" stroke="#e7b66c" stroke-width="2"/>')
    for j in range(1,9):
        t=j/9;x=l+(r-l)*t;y=19+92*t*(1-t)
        s.append(bloom(x,y,4.7,['#e9a253','#df7c85','#f2cc83'][j%3]))
        if j%2==0:
            s.append(f'<path d="M{x:.1f} {y+5:.1f}v9" stroke="#e0ae6b"/><circle cx="{x:.1f}" cy="{y+16:.1f}" r="3" fill="#ffe7a8"/>')
s.append('<path d="M8 255 Q180 228 320 247 T592 245 V341 H8Z" fill="#ae8263"/><path d="M10 303 Q300 276 590 306 M10 325 Q300 302 590 326" fill="none" stroke="#e1b477" stroke-width="2"/>')

def dancer(x,y,k,cloth,pose=0):
    ident='silk'+cloth[1:]
    rgb=[int(cloth[i:i+2],16) for i in (1,3,5)]
    light='#'+''.join(f'{min(255,c+38):02x}' for c in rgb)
    dark='#'+''.join(f'{max(0,c-38):02x}' for c in rgb)
    a=[f'<defs><linearGradient id="{ident}" x2="1" y2=".7"><stop stop-color="{light}"/><stop offset=".48" stop-color="{cloth}"/><stop offset="1" stop-color="{dark}"/></linearGradient></defs>',
       f'<g transform="translate({x} {y}) scale({k})" stroke="#64483b" stroke-width="1.2" stroke-linejoin="round">',
       '<path d="M-9 48l-2 18-7 4 2 3 13-3 4-22 M7 48l4 16 9 5-1 4-15-4-5-19" fill="#e5bf91"/>',
       f'<path d="M-9 17 Q0 12 9 17 L12 35 Q20 47 23 55 Q0 66-23 55 Q-17 43-10 35Z" fill="url(#{ident})"/>',
       '<path d="M-9 19 Q0 15 9 19 L10 34 Q16 44 20 53 Q0 61-20 53 Q-15 43-9 34Z" fill="url(#brocade)" opacity=".6" stroke="none"/>',
       '<path d="M-20 53 Q0 61 20 53 M-10 34 Q0 38 10 34 M-7 37l-8 17 M0 38v19 M7 37l9 17" fill="none" stroke="#efc77a" stroke-width="1.4"/>',
       '<path d="M-7 63l-3 2 M8 63l4 2" stroke="#f0c67b" stroke-width="2"/>',
       f'<path d="M-8 19 L-17 {9 if pose else 27} -22 {0 if pose else 15} M8 19 L17 {27 if pose else 8} 22 {15 if pose else 0}" fill="none" stroke="#d39b72" stroke-width="5" stroke-linecap="round"/>',
       '<path d="M-7 1 Q-8 11-2 15 Q4 17 8 6 L7 0Z" fill="#c38b65"/><path d="M-9 5 Q-11 -7 0 -8 Q11 -7 9 8 L6 1 Q0 -3-7 3Z" fill="#49383a"/>',
       '<path d="M0 4q3-3 6 0 M4 5l2 3-3 1 M1 11q3 2 5-1" fill="none" stroke="#704636" stroke-width=".85"/><circle cx="4" cy="4" r="1" fill="#403234"/>',
       '<path d="M-8 0 Q0 -9 8 0 M-5 14 Q0 20 5 14" fill="none" stroke="#edc675" stroke-width="2"/><circle cx="-7" cy="10" r="2" fill="#f3c778"/>',
       '<path d="M-8 14q-4 6 0 9 M-12 21 Q-19 28-20 39" fill="none" stroke="#f0b965" stroke-width="1.4"/></g>']
    return ''.join(a)

for x,y,k,c,p in [(28,203,.8,'#ac526a',0),(61,198,.88,'#44877f',1),(94,207,.79,'#d4944c',0),(131,195,.91,'#9b4d73',1),(170,207,.8,'#48857d',0)]:
    s.append(dancer(x,y,k,c,p))
# Horse and embroidered saddle.
s.append('''<g transform="translate(170 41) scale(1.22)" stroke="#654637" stroke-width="1.7" stroke-linejoin="round">
<path d="M58 168 Q43 158 36 172 Q30 181 28 193 Q22 202 13 204 Q32 207 40 192 Q46 175 60 178Z" fill="#72513e"/>
<path d="M55 174 Q53 161 69 155 Q85 150 103 154 Q126 151 147 160 Q153 149 159 131 Q166 116 176 111 Q182 110 186 116 L189 124 Q198 131 196 139 Q192 147 184 145 L175 138 Q169 150 163 170 Q153 189 135 190 Q111 197 78 192 Q58 190 55 174Z" fill="url(#ivory)"/>
<path d="M67 182 Q62 195 64 204 Q64 210 57 217 L51 225 58 230 Q69 220 76 211 L83 188 M99 187 Q102 196 101 207 Q100 212 95 222 L103 228 Q115 218 118 210 L115 187 M136 184 Q142 195 145 205 Q151 215 158 222 L166 218 Q158 207 155 199 Q152 190 151 181" fill="url(#ivory)"/>
<path d="M51 225l10 3-3 5-11-3 M95 224l10 2-2 6-12-2 M157 219l10-3 4 6-12 5" fill="#79533a"/>
<path d="M149 160 Q146 149 154 135 Q161 119 177 109 Q170 121 166 135 Q159 143 159 160Z" fill="#70503b"/>
<path d="M176 113l-1-11 8 10 6-10 1 14" fill="#d6b18c"/>
<circle cx="185" cy="124" r="2.5" fill="#44332e"/>
<path d="M177 121q5-5 10 0 M189 136q4 0 5 3 M172 129q-4 8-7 19 M158 166q-5 11-15 15 M62 166q3-7 13-10 M72 180q-2 10 3 17" fill="none" stroke="#9b7257" stroke-width="1.2"/>
<path d="M152 148q8-15 17-27 M150 154q7-15 16-25 M37 177q-5 14-12 20 M41 175q-5 14-11 21" fill="none" stroke="#c19a70" stroke-width="1"/>
<path d="M166 126l26 9 M173 113l-8 27 M163 141l22 3" fill="none" stroke="#c39147" stroke-width="3"/>
<path d="M62 161 Q100 143 144 158 L139 182 Q104 195 63 181Z" fill="url(#silk)" stroke="#efbe6a" stroke-width="3"/>
<path d="M66 162 Q100 149 140 160 L135 179 Q101 190 66 178Z" fill="url(#brocade)"/>
<path d="M72 182v8m10-5v9m10-7v9m10-7v9m10-9v8m10-10v8" stroke="#e4b35e"/>
<path d="M92 113 Q104 108 116 115 L124 148 109 166 90 166 84 139Z" fill="#eed3a2"/>
<path d="M93 117 L82 143 100 151 105 145 92 137 100 117 M116 117l11 17 23-3 2 6-28 7-13-18" fill="#e6bc84"/>
<path d="M91 158l24 1 10 16-7 9-7-4 3-7-24-8Z" fill="#f0d3a1"/>
<ellipse cx="105" cy="102" rx="10" ry="13" fill="#bd825e"/>
<path d="M104 98q4-3 8 0 M108 100h3 M112 101l2 4-4 1 M104 108q5 4 9 0" fill="none" stroke="#704532" stroke-width="1"/>
<path d="M105 106q3-3 5 0 3-3 5-1" fill="none" stroke="#49342e" stroke-width="1.6"/>
<path d="M92 119 Q101 126 115 119 M94 123 Q103 132 116 125 M88 141 Q101 150 120 145" fill="none" stroke="#b38243" stroke-width="1.5"/>
<path d="M94 132l5-3 5 4-5 4Z M105 136l4-3 4 3-4 4Z" fill="url(#gold)"/>
<path d="M91 99 Q88 85 103 84 Q119 83 122 96 L117 101 Q105 94 91 99Z" fill="#a44357" stroke="#edbd6e" stroke-width="2"/>
<path d="M92 93l26-5 M95 97l25-6 M104 85l3-8 5 8" fill="none" stroke="#f4ce80" stroke-width="2"/>
<path d="M110 98l2 17m3-16 2 16m3-16 1 14" stroke="#f4cf81" stroke-width="1.5" stroke-dasharray="2 2"/>
</g>''')
for x,y,k,c,p in [(419,213,.82,'#b65272',1),(451,204,.92,'#4c8b83',0),(486,212,.86,'#d49a48',1),(521,201,1,'#8c4c73',0),(560,215,.8,'#b86b50',1)]:
    s.append(dancer(x,y,k,c,p))
# Flower sprays and scattered petals frame the scene.
s.extend([spray(8,337,1,.72),spray(592,337,-1,.72)])
def embedded(name,x,y,w,h,extra=''):
    data=base64.b64encode((out/name).read_bytes()).decode('ascii')
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" href="data:image/webp;base64,{data}" {extra}/>'

# The painted dhol and floral sprigs echo the other ceremony illustrations.
s.append(embedded('dhol.webp',20,264,83,53))
s.append(embedded('flower-spray.webp',5,293,70,48))
s.append(embedded('flower-spray.webp',525,293,70,48,'transform="translate(1120 0) scale(-1 1)"'))
for x in range(38,570,22):
    s.append(f'<ellipse cx="{x}" cy="{316+5*sin(x):.1f}" rx="3.5" ry="1.8" fill="#edbe72" transform="rotate(-20 {x} 316)"/>')
save('event-4.svg',600,350,''.join(s))
