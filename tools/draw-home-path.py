# Draws the path on the home page. Every tile has the real proportions: 50 x 25 mm with a 10 mm arrow.
import os
K=4.4; S=7; N='#10294d'; BL='#2f6fc0'; W='#ffffff'; GR='#196b36'
L,H,T,R=50*K,12.5*K,10*K,25*K
cx,cy=R+S/2,R+S/2; x0=cx+R
o=''
def shape(d,c): return f'<path d="{d}" fill="{c}"/>'
def word(x,s,c,z): return f'<text x="{x:.0f}" y="{cy+z*.3:.0f}" font-size="{z}" fill="{c}" stroke="{c}">{s}</text>'
tiles=[('+1',W,GR,62),('Go 5',BL,W,50),('-1 :(',W,GR,50),('Back 3',BL,W,42)]
nx=cx+(R*R-H*H)**.5
o+=shape(f'M{nx:.1f} {cy-H}H{x0}L{x0+T} {cy}L{x0} {cy+H}H{nx:.1f}A{R} {R} 0 1 1 {nx:.1f} {cy-H}Z',BL)
for i,(s,c,k,z) in enumerate(tiles):
    x=x0+i*L; o+=shape(f'M{x} {cy-H}h{L}l{T} {H}l-{T} {H}h-{L}l{T} -{H}z',c)
t=word(cx+4,'START!',W,50)+''.join(word(x0+i*L+T*.9+L/2,s,k,z) for i,(s,c,k,z) in enumerate(tiles))
w=x0+4*L+T+S; h=2*cy
svg=f'''<svg class="path" viewBox="0 0 {w:.0f} {h:.0f}" role="img" aria-label="A path of five tiles: Start, plus 1, Go 5, minus 1 with a sad face, and Back 3">
<g stroke="{N}" stroke-width="{S}" stroke-linejoin="round">{o}</g>
<g text-anchor="middle" stroke-width="1.6">{t}</g>
</svg>
'''
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../_includes/path.svg'),'w').write(svg)
