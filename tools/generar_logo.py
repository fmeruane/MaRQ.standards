# Genera las variantes del logo (SVG, texto a trazos).
# Uso: python3 tools/generar_logo.py <barlow-400.woff2|ttf> <carpeta_salida>
# Requiere: pip install fonttools brotli
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
f=TTFont(sys.argv[1]); out=sys.argv[2]
gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm
cap=f['OS/2'].sCapHeight/upm
hmtx=f['hmtx']
SYM="M0 136.9L136.9 0V99.24L236.14 0V99.24L335.38 0V136.9H254.08V121.3H319.78V37.66L220.54 136.9V37.66L121.3 136.9V37.66L22.06 136.9Z"
SW,SH=335.38,136.9
def text_path(txt,size,x0,base,track):
    pen=SVGPathPen(gs); x=x0; s=size/upm
    for ch in txt:
        g=cmap[ord(ch)]
        tp=TransformPen(pen,(s,0,0,-s,x,base))
        gs[g].draw(tp)
        x+=hmtx[g][0]*s+track*size
    return pen.getCommands(), x-track*size-x0
def width(txt,size,track):
    s=size/upm; return sum(hmtx[cmap[ord(c)]][0]*s for c in txt)+track*size*(len(txt)-1)
# Unidad F = cuerpo base (web .brand). Medidas de site.css
F=100.0
s2=0.95*F; s1=s2*1.405; tr=0.04
H=2.02*F                     # alto símbolo
W=H*SW/SH
gap=0.42*F
capTop1=cap*s1
b1=capTop1; b2=H             # base línea 2 = base del símbolo
def svg(name,body,w,h,fill):
    open(f"{out}/{name}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.2f} {h:.2f}" fill="{fill}"><title>Meruane Arquitectos</title>{body}</svg>\n')
sym=f'<path transform="scale({H/SH:.6f})" d="{SYM}"/>'
p1,w1=text_path("MERUANE",s1,W+gap,b1,tr)
p2,w2=text_path("ARQUITECTOS",s2,W+gap,b2,tr)
wh=W+gap+max(w1,w2)
hbody=sym+f'<path d="{p1}"/><path d="{p2}"/>'
# vertical: símbolo arriba, nombre debajo alineado a la izquierda
vg=0.5*F
tw=max(w1,w2)
symV=f'<path transform="scale({H/SH:.6f})" d="{SYM}"/>'
q1,_=text_path("MERUANE",s1,0,H+vg+cap*s1,tr)
q2,_=text_path("ARQUITECTOS",s2,0,H+vg+cap*s1+(b2-b1),tr)
vh=H+vg+cap*s1+(b2-b1)
vw=max(W,tw)
vbody=symV+f'<path d="{q1}"/><path d="{q2}"/>'
for suf,col in (("pos","#141515"),("neg","#E9E9E6")):
    svg(f"logo-horizontal-{suf}",hbody,wh,H+0.12*s2,col)
    svg(f"logo-vertical-{suf}",vbody,vw,vh+0.12*s2,col)
    svg(f"logo-simbolo-{suf}",f'<path d="{SYM}"/>',SW,SH,col)
print("cap",cap,"w1",w1,"w2",w2,"W",W)
