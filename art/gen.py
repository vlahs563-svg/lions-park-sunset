# Generates art/scene.svg: blue stands under a sunset sky, seen from the field.
import random, sys, math
random.seed(11)
W=1920
o=[]; A=o.append
def u(x): return (x-960)/960
def roof(x): return 548-70*u(x)**2          # roof edge rises toward the near ends
def wall(x): return 870+40*u(x)**2          # wall top drops toward the near ends
def lerp(x,t): return roof(x)+(wall(x)-roof(x))*t
XS=list(range(-40,W+41,80))
def band(t0,t1,cls,extra=''):
    top=' '.join(f'{x},{lerp(x,t0):.0f}' for x in XS)
    bot=' '.join(f'{x},{lerp(x,t1):.0f}' for x in reversed(XS))
    return f'<polygon class="{cls}" {extra} points="{top} {bot}"/>'
def line(t):
    return 'M'+' L'.join(f'{x} {lerp(x,t):.0f}' for x in XS)

A('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1032" preserveAspectRatio="xMidYMid slice">
<style>
/* golden dusk in light mode, the hour after in dark mode */
.s0 { stop-color: #141a46; }
.s1 { stop-color: #2a3272; }
.s2 { stop-color: #5e3f7c; }
.s3 { stop-color: #c4605a; }
.s4 { stop-color: #f29a5a; }
.cb { fill: #43335f; }
.cs { fill: #2c2550; }
.cl { fill: #e9806a; }
.cl2 { fill: #ffb070; }
.wisp { fill: #b8708c; }
.roof { fill: #c9cfdc; }
.under { fill: #0b1030; }
.tier { fill: #173a8c; }
.tier2 { fill: #1a46a6; }
.ribbon { fill: #0c1636; }
.row { stroke: #2d5cc0; }
.aisle { stroke: #0e2560; }
.wallc { fill: #0f1d4a; }
.track { fill: #7a5236; }
.grassA { fill: #2c6a44; }
.grassB { fill: #317650; }
.stars { opacity: 1; }
@media (prefers-color-scheme: light) {
  .s0 { stop-color: #3558b0; }
  .s1 { stop-color: #5f7ccc; }
  .s2 { stop-color: #c79ac0; }
  .s3 { stop-color: #fb9d72; }
  .s4 { stop-color: #ffd36a; }
  .cb { fill: #7d6498; }
  .cs { fill: #5e4c84; }
  .cl { fill: #ff9a80; }
  .cl2 { fill: #ffcf8a; }
  .wisp { fill: #f2b4b8; }
  .roof { fill: #eef0f6; }
  .under { fill: #1a2350; }
  .tier { fill: #1f4fb4; }
  .tier2 { fill: #2a5fcc; }
  .ribbon { fill: #13214f; }
  .row { stroke: #4f80e0; }
  .aisle { stroke: #17388a; }
  .wallc { fill: #16296a; }
  .track { fill: #b07a52; }
  .grassA { fill: #3f8c52; }
  .grassB { fill: #47965a; }
  .stars { opacity: 0; }
}
.drift { animation: drift 150s ease-in-out infinite alternate; }
.drift2 { animation: drift 210s ease-in-out infinite alternate-reverse; }
@keyframes drift { from { transform: translateX(-60px); } to { transform: translateX(60px); } }
.glow { animation: breathe 10s ease-in-out infinite alternate; }
@keyframes breathe { from { opacity: 0.8; } to { opacity: 1; } }
.tw1 { animation: breathe 7s ease-in-out infinite alternate; }
.tw2 { animation: breathe 11s ease-in-out infinite alternate-reverse; }
.scroll { animation: scroll 40s linear infinite; }
@keyframes scroll { from { transform: translateX(0); } to { transform: translateX(-240px); } }
.towel { fill: #f2c230; }
.wv { animation: cheer 4.5s ease-in-out infinite; transform-box: fill-box; transform-origin: 50% 100%; }
@keyframes cheer {
  0% { transform: none; }
  10% { transform: translateY(-9px) skewX(-3deg); }
  20% { transform: translateY(-4px) skewX(3deg); }
  30% { transform: translateY(-1px) skewX(-1deg); }
  40% { transform: none; }
  100% { transform: none; }
}
.w0 { animation-delay: -4.500s; }
.w1 { animation-delay: -4.375s; }
.w2 { animation-delay: -4.250s; }
.w3 { animation-delay: -4.125s; }
.w4 { animation-delay: -4.000s; }
.w5 { animation-delay: -3.875s; }
.w6 { animation-delay: -3.750s; }
.w7 { animation-delay: -3.625s; }
.w8 { animation-delay: -3.500s; }
.w9 { animation-delay: -3.375s; }
.w10 { animation-delay: -3.250s; }
.w11 { animation-delay: -3.125s; }
.w12 { animation-delay: -3.000s; }
.w13 { animation-delay: -2.875s; }
.w14 { animation-delay: -2.750s; }
.w15 { animation-delay: -2.625s; }
.w16 { animation-delay: -2.500s; }
.w17 { animation-delay: -2.375s; }
.w18 { animation-delay: -2.250s; }
.w19 { animation-delay: -2.125s; }
.w20 { animation-delay: -2.000s; }
.w21 { animation-delay: -1.875s; }
.w22 { animation-delay: -1.750s; }
.w23 { animation-delay: -1.625s; }
.tw { transform-box: fill-box; transform-origin: center; animation: twirl 1.4s ease-in-out infinite alternate; }
.tw.b { animation-direction: alternate-reverse; animation-duration: 1.7s; }
@keyframes twirl { from { transform: rotate(-35deg) translateY(1px); } to { transform: rotate(35deg) translateY(-3px); } }
@media (prefers-color-scheme: light) { .towel { fill: #ffd53e; } }
.birds { animation: fly 110s linear infinite; }
@keyframes fly { from { transform: translate(-200px, 40px); } to { transform: translate(2200px, -80px); } }
</style>
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" class="s0"/><stop offset="0.34" class="s1"/><stop offset="0.56" class="s2"/><stop offset="0.78" class="s3"/><stop offset="1" class="s4"/>
</linearGradient>
<radialGradient id="sun" cx="0.5" cy="0.5" r="0.5">
<stop offset="0" stop-color="#fff6d8"/><stop offset="0.12" stop-color="#ffe0a0" stop-opacity="0.95"/><stop offset="0.45" stop-color="#ffb070" stop-opacity="0.45"/><stop offset="1" stop-color="#ff8a5a" stop-opacity="0"/>
</radialGradient>
<radialGradient id="lamp" cx="0.5" cy="0.5" r="0.5">
<stop offset="0" stop-color="#fff8e6" stop-opacity="0.9"/><stop offset="0.3" stop-color="#fff0c8" stop-opacity="0.3"/><stop offset="1" stop-color="#ffe8b0" stop-opacity="0"/>
</radialGradient>
<filter id="soft1" x="-10%" y="-50%" width="120%" height="200%"><feGaussianBlur stdDeviation="2"/></filter>
<filter id="soft2" x="-10%" y="-80%" width="120%" height="260%"><feGaussianBlur stdDeviation="6"/></filter>
<pattern id="crowd" width="12" height="9" patternUnits="userSpaceOnUse">
<circle cx="2" cy="2" r="1.3" fill="#7fa8ff"/><circle cx="8" cy="3" r="1.2" fill="#e8eefc"/><circle cx="5" cy="7" r="1.3" fill="#3f6fd8"/><circle cx="11" cy="7.5" r="1" fill="#9cc0ff"/>
</pattern>
<pattern id="crowd2" width="16" height="12" patternUnits="userSpaceOnUse">
<circle cx="3" cy="3" r="1.8" fill="#7fa8ff"/><circle cx="11" cy="4" r="1.6" fill="#e8eefc"/><circle cx="7" cy="9.5" r="1.8" fill="#3f6fd8"/><circle cx="14.5" cy="10" r="1.4" fill="#9cc0ff"/>
</pattern>
<linearGradient id="shade" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#000" stop-opacity="0.35"/><stop offset="1" stop-color="#000" stop-opacity="0"/>
</linearGradient>
</defs>

<!-- sky -->
<rect width="1920" height="760" fill="url(#sky)"/>
<g class="stars" fill="#fff4dc">
<g class="tw1"><circle cx="420" cy="50" r="1.5"/><circle cx="1130" cy="40" r="1.4"/><circle cx="1500" cy="70" r="1.3"/><circle cx="1760" cy="30" r="1.2"/></g>
<g class="tw2"><circle cx="760" cy="24" r="1.2"/><circle cx="300" cy="110" r="1.1"/><circle cx="1320" cy="90" r="1.1"/><circle cx="1860" cy="120" r="1.3"/></g>
</g>
<!-- the sun going down behind the stands -->
<circle cx="1300" cy="540" r="420" fill="url(#sun)" opacity="0.9"/>
<circle cx="1300" cy="536" r="30" fill="#fff4d6"/>
''')

# clouds: bodies of overlapping ellipses with sunlit undersides
CLOUDS=[]
def cloud(cx,cy,w,h,n,cls='drift'):
    # long streaky masses, drawn once and reused: a lit copy sits a little lower,
    # so only the underside rim glows
    els=[]
    for i in range(n):
        x=cx+random.uniform(-w/2,w/2)*(1-i/n*0.4); y=cy+random.uniform(-h/2,h/2)
        rx=random.uniform(w*0.12,w*0.32); ry=random.uniform(h*0.10,h*0.22)
        els.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.0f}" ry="{ry:.0f}"/>')
    cid=f'c{len(CLOUDS)}'
    CLOUDS.append(f'<g id="{cid}">'+''.join(els)+'</g>')
    u_=lambda dx,dy,c,extra='': f'<use href="#{cid}" x="{dx}" y="{dy}" class="{c}" {extra}/>'
    return (f'<g class="{cls}"><g opacity="0.85" filter="url(#soft2)">{u_(8,12,"cl2")}</g>'
            f'<g filter="url(#soft1)">{u_(3,6,"cl")}{u_(0,0,"cb")}</g></g>')
A('<!-- high wisps -->')
A('<g class="drift2 wisp" opacity="0.7">'+''.join(
  f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}"/>' for x,y,rx,ry in
  [(300,90,180,8),(520,70,120,6),(1180,120,220,9),(1460,80,150,7),(1720,150,190,8),(860,180,160,7),(150,210,130,6)])+'</g>')
A('<!-- big clouds lit from below -->')
A(cloud(380,250,760,90,18,'drift'))
A(cloud(1540,200,820,100,20,'drift2'))
A(cloud(1020,360,640,60,14,'drift'))
A(cloud(240,410,420,44,10,'drift2'))
A(cloud(1700,400,460,46,10,'drift'))
A(cloud(760,140,420,36,8,'drift2'))
A('''<g class="birds" fill="none" stroke="#2a1f3c" stroke-width="2" stroke-linecap="round" opacity="0.5">
<path d="M0 300 q8 -7 16 0 q8 -7 16 0"/><path d="M40 284 q6 -5 12 0 q6 -5 12 0"/><path d="M30 320 q5 -4 10 0 q5 -4 10 0"/>
</g>''')

# light towers standing on the roof
A('<!-- light towers on the roof -->')
tw=[];lm=[];ha=[]
for x,h,s in [(170,170,1.15),(640,120,0.9),(1640,130,0.95),(1860,180,1.2)]:
    y0=roof(x)
    top=y0-h
    tw.append(f'<rect x="{x-3*s:.0f}" y="{top:.0f}" width="{6*s:.0f}" height="{h:.0f}"/>')
    tw.append(f'<rect x="{x-14*s:.0f}" y="{y0-8:.0f}" width="{28*s:.0f}" height="10"/>')
    bw=84*s; bh=56*s
    tw.append(f'<rect x="{x-bw/2:.0f}" y="{top-bh:.0f}" width="{bw:.0f}" height="{bh:.0f}" rx="3"/>')
    for r in range(3):
        for c in range(5):
            lm.append(f'M{x-bw/2+5*s+c*(bw-10*s)/5:.0f} {top-bh+5*s+r*(bh-10*s)/3:.0f}h{(bw-10*s)/5-3*s:.0f}v{(bh-10*s)/3-3*s:.0f}h{-((bw-10*s)/5-3*s):.0f}z')
    ha.append(f'<circle cx="{x}" cy="{top-bh/2:.0f}" r="{150*s:.0f}" fill="url(#lamp)"/>')
A('<g class="under" stroke="#0b1030">'+''.join(tw)+'</g>')
A('<path fill="#fff6dc" d="'+''.join(lm)+'"/>')
A('<g class="glow">'+''.join(ha)+'</g>')

# stands
A('<!-- the stands, seen from the field -->')
A(band(-0.05,-0.035,'under'))
A(band(-0.035,0.0,'roof'))
A('<path d="'+line(-0.012)+'" fill="none" stroke="#9aa3bd" stroke-width="1.5" opacity="0.7"/>')
A(band(0.0,0.06,'under'))
# canopy lights under the roof
cl=[f'<circle cx="{x}" cy="{lerp(x,0.035):.0f}" r="2"/>' for x in range(30,W,80)]
A('<g fill="#fff3d0" class="glow">'+''.join(cl)+'</g>')
A(band(0.06,0.42,'tier'))
A(band(0.06,0.42,'','fill="url(#crowd)" opacity="0.75"'))
A('<path class="row" stroke-width="1.2" fill="none" opacity="0.6" d="'+' '.join(line(t) for t in [0.12,0.18,0.24,0.30,0.36])+'"/>')
A(band(0.06,0.16,'','fill="url(#shade)"'))
# ribbon board with scrolling blocks
A(band(0.42,0.50,'ribbon'))
rb=[]
for i in range(-2,22):
    x=i*120
    rb.append((f'M{x} 0h70v1h-70z', f'M{x+78} 0h30v1h-30z'))
A(f'<g opacity="0.85"><g class="scroll"><g transform="translate(0,{lerp(960,0.45):.0f}) scale(1,7)"><path fill="#5b8dff" d="'+''.join(a for a,_ in rb)+'"/><path fill="#f5efe2" d="'+''.join(b for _,b in rb)+'"/></g></g></g>')
A(band(0.50,0.90,'tier2'))
A(band(0.50,0.90,'','fill="url(#crowd2)" opacity="0.8"'))
A('<path class="row" stroke-width="1.4" fill="none" opacity="0.6" d="'+' '.join(line(t) for t in [0.57,0.64,0.71,0.78,0.85])+'"/>')
A(band(0.50,0.58,'','fill="url(#shade)"'))
# aisles
ai=[]
for x in range(80,W,220):
    ai.append(f'M{x} {lerp(x,0.07):.0f} L{x+(x-960)*0.02:.0f} {lerp(x,0.42):.0f}')
    ai.append(f'M{x+110} {lerp(x+110,0.50):.0f} L{x+110+(x+110-960)*0.03:.0f} {lerp(x+110,0.90):.0f}')
A('<path class="aisle" stroke-width="5" fill="none" opacity="0.8" d="'+' '.join(ai)+'"/>')
# phone lights
pl1=[];pl2=[]
for i in range(18):
    x=random.uniform(0,W); t=random.choice([random.uniform(0.08,0.40),random.uniform(0.52,0.88)])
    (pl1 if i%2 else pl2).append(f'<circle cx="{x:.0f}" cy="{lerp(x,t):.0f}" r="{1.6+1.2*u(x)**2:.0f}"/>')
A('<g fill="#fff1c4" class="stars"><g class="tw1">'+''.join(pl1)+'</g><g class="tw2">'+''.join(pl2)+'</g></g>')

# yellow towel card sections: VAMOS on the left, V9 on the right
FONT={
 'V':['10001','10001','10001','10001','01010','01010','00100'],
 'A':['01110','10001','10001','11111','10001','10001','10001'],
 'M':['10001','11011','10101','10101','10001','10001','10001'],
 'O':['01110','10001','10001','10001','10001','10001','01110'],
 'S':['01111','10000','10000','01110','00001','00001','11110'],
 ' ':['00000']*7,
 '9':['01110','10001','10001','01111','00001','00010','01100'],
}
FONT.update({
 '최':['......###.........##', '..###########.....##', '......####........##', '....##....##......##', '..##........##....##', '##............##..##', '..................##', '.......##.........##', '.......##.........##', '################..##', '..................##', '..................##'],
 '강':['.############..##...', '..........##...##...', '.........##....#####', '.......###.....##...', '....###........##...', '.##............##...', '....................', '.....##########.....', '...##..........##...', '...##..........##...', '...##..........##...', '.....##########.....'],
 '삼':['......##.......##...', '......##.......##...', '.....####......#####', '....##..##.....##...', '..##......##...##...', '##..........##.##...', '....................', '...##############...', '...##..........##...', '...##..........##...', '...##..........##...', '...##############...'],
 '성':['......##..........##', '......##..........##', '.....####...########', '....##..##........##', '..##......##......##', '##..........##....##', '....................', '.....##########.....', '...##..........##...', '...##..........##...', '...##..........##...', '.....##########.....'],
})
def cards(text,x0,cw,t0,t1,gap=1):
    cols={}
    col=0
    for ch in text:
        glyph=FONT[ch]; nr=len(glyph)
        for r,bits in enumerate(glyph):
            for c,bit in enumerate(bits):
                if bit not in '1#': continue
                x=x0+(col+c)*cw
                ta=t0+(t1-t0)*r/nr; tb=t0+(t1-t0)*(r+1)/nr
                y=lerp(x,ta); hh=lerp(x,tb)-y
                w_=round(cw-1.6)
                cols.setdefault(x,[]).append(f'M{x+0.8:.0f} {y+0.8:.0f}h{w_}v{hh-1.6:.0f}h-{w_}z')
        col+=len(glyph[0])+gap
    byk={}
    for x,cells in sorted(cols.items()):
        byk.setdefault(int(x/W*24)%24,[]).extend(cells)
    out=[f'<path class="wv w{k}" d="{"".join(cells)}"/>' for k,cells in sorted(byk.items())]
    return '<g class="towel">'+''.join(out)+'</g>'
A('<!-- VAMOS V9 in yellow towels -->')
# VAMOS V9 together across the upper tier, 최강삼성 wide across the first floor
A(cards('VAMOS V9',960-47*19/2,19,0.09,0.40))
A(cards('최강삼성',960-83*13/2,13,0.53,0.88,gap=1))
# towels swung here and there in the lower tier
tw1=[];tw2=[]
for i in range(24):
    x=random.choice([random.uniform(0,360),random.uniform(1560,W)]); t=random.uniform(0.54,0.86); k=1+0.6*u(x)**2
    r=f'<rect class="tw{" b" if i%2 else ""}" x="{x:.0f}" y="{lerp(x,t):.0f}" width="{9*k:.0f}" height="{6*k:.0f}" rx="1"/>'
    tw1.append(r)
A('<g class="towel">'+''.join(tw1)+'</g>')
# wall with yellow line, then field
A(band(0.90,0.96,'wallc'))
A(band(0.96,1.0,'track'))
A('<path d="'+line(0.90)+'" fill="none" stroke="#f5c542" stroke-width="3"/>')
ft=' '.join(f'{x},{wall(x):.0f}' for x in XS)
A(f'<polygon class="track" points="{ft} 1960,1032 -40,1032"/>')
def field_line(dy): return ' '.join(f'{x},{wall(x)+dy*(1+0.5*u(x)**2):.0f}' for x in XS)
A(f'<polygon class="grassA" points="{field_line(22)} 1960,1032 -40,1032"/>')
for k,(d0,d1) in enumerate([(36,52),(70,92),(116,146)]):
    top=field_line(d0); bot=' '.join(reversed(field_line(d1).split(' ')))
    A(f'<polygon class="grassB" points="{top} {bot}"/>')
A('<defs>'+''.join(CLOUDS)+'</defs>')
A('</svg>')
open(sys.argv[1],'w').write('\n'.join(o)+'\n')
