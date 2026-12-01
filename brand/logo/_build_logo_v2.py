# Generates turco.studio logo v2: TURCO set in real Bodoni Moda outlines on a symmetric arch + monoline "studio".
# Font: Bodoni Moda (SIL OFL 1.1, Indestructible Type / Owen Earl), from github.com/google/fonts -> ofl/bodonimoda.
# A copy + license live in brand/fonts/ (BodoniModa.ttf variable wght 400-900, opsz 6-96; OFL.txt). Outlining
# the font into a logo is permitted by the OFL. Only needed to REGENERATE the logo; the SVGs are pure paths.
# run: <python with fontTools> -I brand/logo/_build_logo_v2.py   (writes brand/logo/*-v2*.svg and site/assets/*)
import math, os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
FONT=os.path.join(ROOT,'brand','fonts','BodoniModa.ttf')
def f(n): return ('%.2f'%n).rstrip('0').rstrip('.')

WGHT=700; OPSZ=96       # wordmark instance (max display contrast)
WGHT_FAV=800; OPSZ_FAV=14   # favicon: heavier + low optical size (sturdier hairlines/serifs) so it holds at 16px
WGHT_NAV=700; OPSZ_NAV=28   # compact nav wordmark (~100px wide): thicker hairlines
CAP=100.0               # glyph space: cap height normalised to 100, baseline y=0, y grows downward

_cache={}
def glyphs(wght,opsz=OPSZ):
    """-> {char: (path_d, (xmin,xmax), advance)} scaled so cap height (T) == CAP, y flipped, origin at baseline."""
    if (wght,opsz) in _cache: return _cache[(wght,opsz)]
    ft=instancer.instantiateVariableFont(TTFont(FONT),{'wght':wght,'opsz':opsz},inplace=False)
    gs=ft.getGlyphSet(); cmap=ft.getBestCmap()
    bp=BoundsPen(gs); gs[cmap[ord('T')]].draw(bp); k=CAP/bp.bounds[3]
    out={}
    for ch in 'TURCO':
        g=gs[cmap[ord(ch)]]
        sp=SVGPathPen(gs,ntos=lambda v:f(v)); g.draw(TransformPen(sp,(k,0,0,-k,0,0)))
        b=BoundsPen(gs); g.draw(b)
        out[ch]=(sp.getCommands(),(b.bounds[0]*k,b.bounds[2]*k),g.width*k,(-b.bounds[3]*k,-b.bounds[1]*k))
    _cache[(wght,opsz)]=out; return out

GAP_TU=11; GAP_UR=14; GAP_RC=11; GAP_CO=11
# ---- "studio": monoline geometric lowercase, x-height 14 (stroke paths) ----
STUDIO=[ # (path, advance)
 ("M10.4,3.2C9.4,1.4 7.6,.9 5.9,.9C3.4,.9 1.7,2.2 1.7,4C1.7,7.4 10.6,6.2 10.6,10.2C10.6,12.2 8.7,13.1 6,13.1C3.5,13.1 1.6,12.2 .9,10",12.4),
 ("M5,-5.5V9.6C5,12.1 6.2,13.1 8.2,13.1H9.6M.4,1.2H9.4",10.8),
 ("M1.7,0V9.2A4.6,4.6 0 0 0 10.9,9.2M10.9,0V14",13),
 ("M13.2,-8V14M13.2,7A6,6 0 1 1 1.2,7A6,6 0 1 1 13.2,7Z",15.6),
 ("M1.7,0V14",4.6),
 ("M13.2,7A6,6 0 1 1 1.2,7A6,6 0 1 1 13.2,7Z",14.6)]

# ink-bbox gaps (glyph space, cap=100) between neighbours, optically tuned: straight/serif pairs a bit wider,
# round neighbours (C,O overshoot and curve away) tighter. Measured between outlines, not advances.
GAPS={'TU':GAP_TU,'UR':GAP_UR,'RC':GAP_RC,'CO':GAP_CO}

def wordmark(R=1500,gscale=1.0,wght=WGHT,opsz=OPSZ):
    G=glyphs(wght,opsz)
    items=[]; pos=0
    for i,ch in enumerate('TURCO'):
        d,(x0,x1),adv,(y0,y1)=G[ch]; w=x1-x0
        items.append(dict(n=ch,d=d,off=-(x0+x1)/2,w=w,c=pos+w/2,y0=y0,y1=y1))
        if i<4: pos+=w+GAPS['TURCO'[i]+'TURCO'[i+1]]*gscale
    mid=(items[0]['c']+items[-1]['c'])/2   # T and O centres mirror about the apex
    out=[]; pts=[]
    for it in items:
        s=it['c']-mid; phi=s/R; x=R*math.sin(phi); y=R*(1-math.cos(phi)); deg=math.degrees(phi)
        out.append(f'<g transform="translate({f(x)} {f(y)}) rotate({f(deg)}) translate({f(it["off"])} 0)"><path d="{it["d"]}"/></g>')
        pts.append((it['n'],x,y,deg,it['w'],it['y0'],it['y1']))
    return out,pts

def studio(color,sw):
    x=0; parts=[]
    for i,(d,adv) in enumerate(STUDIO):
        parts.append(f'<path transform="translate({f(x)} 0)" d="{d}"/>')
        if i==4: parts.append(f'<rect x="{f(x+.1)}" y="-9" width="3.2" height="3.2" fill="{color}" stroke="none"/>')
        x+=adv+1.2
    return f'<g fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="butt" stroke-linejoin="miter">{"".join(parts)}</g>',x-1.2

def build_logo(ink,accent,sc=1.15,sw=2.7,gap=18,pad=14,wght=WGHT,opsz=OPSZ,gscale=1.0):
    groups,pts=wordmark(gscale=gscale,wght=wght,opsz=opsz)
    xs=[];ys=[]
    for n,x,y,deg,w,ya,yb in pts:
        r=math.radians(deg)
        for cx_ in (-w/2,w/2):
            for cy_ in (ya,yb):
                xs.append(x+cx_*math.cos(r)-cy_*math.sin(r)); ys.append(y+cx_*math.sin(r)+cy_*math.cos(r))
    x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
    st,stw=studio(accent,sw/sc)
    O=pts[-1]; stx=x1-stw*sc; sty=O[2]+gap      # top of studio x-height, under the arch end
    y1b=max(y1,sty+14*sc+sw*.6+1)
    W=x1-x0+2*pad; H=(y1b-(y0-pad))+pad
    vb=f"{f(x0-pad)} {f(y0-pad)} {f(W)} {f(H)}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-labelledby="t">'
         f'<title id="t">turco.studio</title><g fill="{ink}">{"".join(groups)}</g>'
         f'<g transform="translate({f(stx)} {f(sty)}) scale({sc})">{st}</g></svg>\n')

def build_favicon():
    d,(x0,x1),adv,(ya,yb)=glyphs(WGHT_FAV,OPSZ_FAV)['T']; w=x1-x0
    sc=.215
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><title>turco.studio</title>'
            f'<rect width="32" height="32" rx="6" fill="#0A0A0A"/>'
            f'<path fill="#F5F5F3" transform="translate({f(15.4-(x0+x1)/2*sc)} 27) scale({sc})" d="{d}"/>'
            f'<circle cx="26" cy="24.6" r="2.3" fill="#3AA6A6"/></svg>\n')

if __name__=='__main__':
    light=build_logo('#F5F5F3','#3AA6A6')            # for dark backgrounds
    dark=build_logo('#0A0A0A','#004D4D')             # for light backgrounds
    nav=build_logo('#F5F5F3','#3AA6A6',sc=1.55,sw=3.5,gap=14,wght=WGHT_NAV,opsz=OPSZ_NAV,gscale=.9)   # compact nav: larger, heavier studio
    fav=build_favicon()
    for name,txt in [('turco-logo-v2.svg',light),('turco-logo-v2-dark.svg',dark),('turco-logo-v2-nav.svg',nav),('favicon-v2.svg',fav)]:
        open(os.path.join(HERE,name),'w').write(txt)
    A=os.path.join(ROOT,'site','assets'); os.makedirs(A,exist_ok=True)
    for name,txt in [('turco-logo.svg',light),('turco-logo-dark.svg',dark),('turco-logo-nav.svg',nav),('favicon.svg',fav)]:
        open(os.path.join(A,name),'w').write(txt)
