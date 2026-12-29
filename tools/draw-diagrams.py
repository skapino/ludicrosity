# Redraws the size diagrams. Run from the main folder: python3 tools/draw-diagrams.py
O='images/';N='#10294d';B='#2f6fc0';W='#ffffff';K=8
F='font-family="Courier New, Courier, monospace" font-weight="700" fill="%s"'%N
def T(x,y,s,sz=26,rot=0,a='middle'): 
    r=f' transform="rotate({rot} {x} {y})"' if rot else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{sz}" text-anchor="{a}" {F}{r}>{s}</text>'
def L(x1,y1,x2,y2,ar=0,w=2.5):
    m=' marker-start="url(#a)" marker-end="url(#a)"' if ar==2 else ' marker-end="url(#a)"' if ar else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{N}" stroke-width="{w}"{m}/>'
D='<defs><marker id="a" viewBox="0 0 10 10" refX="9.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="%s"/></marker></defs>'%N
def H(x1,x2,y,s,ya=None):   # horizontal size, with guide lines up to ya
    g=''.join(L(x,y+(8 if ya<y else -8),x,ya,0,1.3) for x in(x1,x2)) if ya is not None else ''
    return g+L(x1,y,x2,y,2)+T((x1+x2)/2,y-9,s)
def V(y1,y2,x,s,xa=None):
    g=''.join(L(x+(8 if xa<x else -8),y,xa,y,0,1.3) for y in(y1,y2)) if xa is not None else ''
    return g+L(x,y1,x,y2,2)+T(x-9,(y1+y2)/2,s,26,-90)
def tile(d): return f'<path d="{d}" fill="{B}" stroke="{N}" stroke-width="5" stroke-linejoin="round"/>'
def svg(n,w,h,t,b): open(O+n+'.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{t}"><title>{t}</title>{D}<rect width="{w}" height="{h}" fill="{W}"/>{b}</svg>\n')
def wt(x,y,s,z): return f'<text x="{x}" y="{y}" font-size="{z}" text-anchor="middle" font-family="Courier New, Courier, monospace" font-weight="700" fill="{W}">{s}</text>'
# straight
x,y=90,70;k=K;p=lambda a,b:f'{x+a*k} {y+b*k}'
b=tile(f'M{p(0,0)}L{p(50,0)}L{p(60,12.5)}L{p(50,25)}L{p(0,25)}L{p(10,12.5)}Z')+wt(x+32*k,y+12.5*k+18,'Blank',52)
b+=V(y,y+25*k,x-28,'25',x)+H(x,x+10*k,y+25*k+42,'10',y+25*k)+H(x+50*k,x+60*k,y+25*k+42,'10',y+25*k)+L(x+60*k,y+12.5*k+6,x+60*k,y+25*k,0,1.3)+H(x,x+50*k,y+25*k+92,'50',y+25*k)
b+=f'<rect x="{x}" y="{y+400}" width="{50*k}" height="{3*k}" fill="{B}" stroke="{N}" stroke-width="4"/>'+f'<rect x="{x}" y="{y+400-k}" width="{k}" height="{k}" fill="{N}"/><rect x="{x+49*k}" y="{y+400-k}" width="{k}" height="{k}" fill="{N}"/>'
b+=T(x,y+372,'From the side: 3 thick, 1 border',24,0,'start')+V(y+400,y+424,x+50*k+44,'',x+50*k)+T(x+50*k+58,y+421,'3',26,0,'start')
svg('size-straight',650,540,'Straight tile sizes in millimeters: 50 long, 25 wide, with a 10 arrow in and a 10 arrow out, 3 thick with a 1 border',b.replace('></text>','></text>'))
# start
k=8;cx,cy=260,240;q=lambda a,b:f'{cx+a*k:.1f} {cy+b*k:.1f}'
b=tile(f'M{q(21.65,-12.5)}L{q(25,-12.5)}L{q(35,0)}L{q(25,12.5)}L{q(21.65,12.5)}A{25*k} {25*k} 0 1 1 {q(21.65,-12.5)}Z')+wt(cx-10,cy+20,'START!',62)
b+=V(cy-12.5*k,cy+12.5*k,cx+35*k+42,'25',cx+25*k)+H(cx+25*k,cx+35*k,cy+12.5*k+50,'10',cy+12.5*k)+L(cx+35*k,cy+6,cx+35*k,cy+12.5*k,0,1.3)+H(cx-25*k,cx+25*k,cy+25*k+44,'50',cy)
svg('size-start',650,510,'Start tile sizes in millimeters: a 50 circle with an arrow out that is 25 wide and 10 long',b)
# turn
k=8;x,y=110,110;p=lambda a,b:f'{x+a*k} {y+b*k}'
b=tile(f'M{p(0,25)}L{p(20,25)}A{5*k} {5*k} 0 0 0 {p(25,20)}L{p(25,0)}L{p(37.5,-10)}L{p(50,0)}L{p(50,25)}A{25*k} {25*k} 0 0 1 {p(25,50)}L{p(0,50)}L{p(10,37.5)}Z')
b+=V(y+25*k,y+50*k,x-28,'25',x)+V(y,y+50*k,x-72,'50',x+25*k)+H(x,x+50*k,y+50*k+50,'50',y+25*k)+V(y-10*k,y,x+50*k+44,'10',x+50*k)+L(x+37.5*k+6,y-10*k,x+50*k,y-10*k,0,1.3)+V(y,y+25*k,x+50*k+44,'25',x+50*k)+H(x,x+20*k,y+25*k-18,'20')+L(x+14*k,y+13*k,x+22.6*k,y+22.6*k,1)+T(x+12.5*k,y+12.5*k,'R6')
b+=f'<text x="{x+34*k}" y="{y+33*k}" font-size="26" text-anchor="end" font-family="Courier New, Courier, monospace" font-weight="700" fill="{W}">R25</text><line x1="{x+34.8*k}" y1="{y+34*k}" x2="{x+42*k}" y2="{y+42*k}" stroke="{W}" stroke-width="2.5"/>'
svg('size-turn',620,590,'Turn tile sizes in millimeters: 50 by 50, 25 wide, with a 10 arrow in and a 10 arrow out, R6 inside corner and R25 outside corner',b)
# game pieces
k=11;x,y=150,60
b=f'<path d="M{x} {y+32*k}C{x-8} {y+29.5*k} {x+3.6*k} {y+28*k} {x+5*k} {y+24*k}C{x+6.6*k} {y+18*k} {x+7*k} {y+11*k} {x+7.1*k} {y+5.6*k}L{x+8.9*k} {y+5.6*k}C{x+9*k} {y+11*k} {x+9.4*k} {y+18*k} {x+11*k} {y+24*k}C{x+12.4*k} {y+28*k} {x+16*k+8} {y+29.5*k} {x+16*k} {y+32*k}Z" fill="#2fa84f" stroke="{N}" stroke-width="5"/><circle cx="{x+8*k}" cy="{y+3*k}" r="{3*k}" fill="#2fa84f" stroke="{N}" stroke-width="5"/>'
b+=V(y,y+32*k,x-46,'32',x+8*k)+H(x,x+16*k,y+32*k+46,'16',y+32*k)
X=x+16*k+90
b+=f'<path d="M{X} {y+32*k}V{y+29*k}L{X+k} {y+28.4*k}H{X+15*k}L{X+16*k} {y+29*k}V{y+32*k}Z" fill="{B}" stroke="{N}" stroke-width="5"/>'+H(X,X+16*k,y+32*k+46,'16',y+32*k)+V(y+29*k,y+32*k,X+16*k+34,'',X+16*k)+T(X+16*k+48,y+31.3*k,'3',26,0,'start')
svg('size-pieces',700,500,'Two example game pieces in millimeters: a tall pawn, 16 wide and 32 high, and a flat disc, 16 wide and 3 high',b)
# loop
def tl(x,y,w=92,h=52,t=20,c=B): return f'<path d="M{x} {y}h{w}l{t} {h/2}l-{t} {h/2}h-{w}l{t} -{h/2}z" fill="{c}" stroke="{N}" stroke-width="4" stroke-linejoin="round"/>'
b=''
for i in range(6): b+=tl(152+i*96,150,c=[W,B][i%2])
b+=f'<path d="M150 150L166 176L150 202H136A54 54 0 1 1 136 150Z" fill="{B}" stroke="{N}" stroke-width="4" stroke-linejoin="round"/>'+wt(92,185,'START',27)
b+=f'<path d="M756 172C800 120 720 48 420 48C200 48 96 56 90 116" fill="none" stroke="{N}" stroke-width="5" stroke-dasharray="4 13" stroke-linecap="round"/><path d="M76 98L90 118L106 100" fill="none" stroke="{N}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
svg('path-loop',800,250,'A path of tiles. A dotted line runs from the end of the path back to Start.',b)
