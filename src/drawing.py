"""Generate an original section drawing of the nominal 0.8 mm quote geometry."""
from math import sin, cos, pi
from pathlib import Path
import generate as g

WALL = 0.8
ink, dim, line, base = '#1b3043', '#495f72', '#8398a4', '#d2dde1'
up, lo, paper = '#007c79', '#9d4c22', '#fcfbf7'
out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="850" viewBox="0 0 1240 850">',
       '<title>Aufsteckhülsen mit 0,8 mm Wandstärke im Längsschnitt</title>']
add = out.append


def rect(x,y,w,h,color):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>')


def text(x,y,value,size=18,color=ink,weight=400,anchor='start'):
    add(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" '
        f'font-size="{size}" fill="{color}" font-weight="{weight}" '
        f'text-anchor="{anchor}">{value}</text>')


def rule(x1,y1,x2,y2,c=line,w=1,dash='none'):
    add(f'<path d="M{x1:.2f} {y1:.2f} L{x2:.2f} {y2:.2f}" fill="none" stroke="{c}" '
        f'stroke-width="{w}" stroke-dasharray="{dash}"/>')


def hdim(x1,x2,y):
    rule(x1,y,x2,y,ink)
    for x in (x1,x2):
        rule(x-4,y+4,x+4,y-4,ink,1.5)


def vdim(x,y1,y2):
    rule(x,y1,x,y2,ink)
    for y in (y1,y2):
        rule(x-4,y+4,x+4,y-4,ink,1.5)


def arc(c,r,a,b):
    return [g.point(c,r,a+(b-a)*j/64) for j in range(65)]


def upper(d, ref=False):
    c1,r1,c2,r2,a = g.shoulder()
    return ([(g.BODY_RADIUS+d, g.SEAM if ref else g.SEAM+g.GAP/2)] +
            arc(c1,r1+d,0,a) + arc(c2,r2-d,pi+a,pi) +
            [(g.NECK_RADIUS+d, 200 if ref else g.UPPER_RIM)])


def lower(d, ref=False):
    c = (g.BODY_RADIUS-g.HEEL_RADIUS,g.HEEL_RADIUS)
    return (arc(c,g.HEEL_RADIUS+d,-pi/2 if ref else -g.HEEL_END_ANGLE,0) +
            [(g.BODY_RADIUS+d, g.SEAM if ref else g.SEAM-g.GAP/2)])


def poly(segments,fill,mapper):
    xy = ' '.join('%.3f,%.3f' % mapper(x,z) for x,z in segments)
    add(f'<polygon points="{xy}" fill="{fill}"/>')


rect(0,0,1240,850,paper)
text(48,58,'Aufsteckhülsen für Gewürzmühlen',34,ink,700)
text(49,92,'Längsschnitt   /   AlSi10Mg   /   Vorentwurf für die Preisabfrage',19,dim)
text(1192,61,'0,8 mm',31,up,700,'end')
text(1192,90,'Alle Maße in mm',17,dim,400,'end')
rule(48,115,1192,115)
rule(578,146,578,775)
scale, cx, foot = 2.83, 295, 756

def Y(z):
    return foot-scale*z

def full(r,z):
    return cx+scale*r,Y(z)

profile = lower(0,True)+upper(0,True)
poly(profile+[(-x,z) for x,z in profile[::-1]],base,full)
rect(cx-19*scale,Y(207),38*scale,7*scale,'#c29b70')
for part,col in [(upper,up),(lower,lo)]:
    boundary = part(g.CLEARANCE)+part(g.CLEARANCE+WALL)[::-1]
    poly(boundary,col,full)
    poly([(-x,z) for x,z in boundary],col,full)
rule(cx,Y(207)-10,cx,foot+10,line,1,'10 5 2 5')
rule(51,foot,527,foot,ink)
rule(83,Y(198),218,Y(198))
vdim(93,Y(198),foot)
text(82,(foot+Y(198))/2+5,'198',17,dim,400,'end')
rule(177,Y(g.SEAM),456,Y(g.SEAM),dim,1,'4 4')
vdim(466,Y(g.SEAM),foot)
text(476,(foot+Y(g.SEAM))/2+6,'82,5',17,dim)
text(cx,259,'Ø 51',18,ink,700,'middle')
hdim(*[cx+s*scale*g.NECK_RADIUS for s in (-1,1)],270)
text(cx,295,'Hals',16,dim,400,'middle')
hdim(*[cx+s*scale*g.BODY_RADIUS for s in (-1,1)],622)
text(cx,612,'Ø 75',18,ink,700,'middle')
text(cx,651,'Bestand',16,dim,400,'middle')
rule(380,Y(143),427,Y(143)-40,up,1.4)
text(432,Y(143)-44,'Oberteil',17,up,700)
rule(187,Y(34),216,Y(34)+22,lo,1.4)
text(223,Y(34)+34,'Unterteil',17,lo,700)
text(466,Y(g.SEAM)-15,'Fuge',17,ink,700,'middle')
text(50,807,'Geometrie des Bestands angenähert',17,dim)
text(618,158,'Drehfuge und Wandstärke',23,ink,700)

S, x0, y0 = 85, 787, 363
xi, xo = x0+S*g.CLEARANCE,x0+S*(g.CLEARANCE+WALL)
yt, yb = y0-S*g.GAP/2,y0+S*g.GAP/2
rect(618,232,x0-618,266,base)
rect(xi,232,xo-xi,yt-232,up)
rect(xi,yb,xo-xi,498-yb,lo)
rule(618,y0,1100,y0,dim,1,'6 4')
text(640,279,'Bestand',18,ink,700)
for x in (x0,xi,xo):
    rule(x,208,x,231)
hdim(x0,xi,218)
hdim(xi,xo,218)
text((x0+xi)/2,201,'0,60',15,ink,700,'middle')
text((xi+xo)/2,201,'0,80',15,up,700,'middle')
text(xo+15,205,'Wand',16,up,700)
rule(xo,yt,1060,yt)
rule(xo,yb,1060,yb)
vdim(1038,yt,yb)
text(1054,y0-7,'1,50',19,ink,700)
text(1054,y0+18,'Spalt',16,dim)
text(948,264,'Oberteil',17,up,700)
text(948,474,'Unterteil',17,lo,700)
text(618,530,'Die Fugenmitte liegt bei z = 82,5. Das radiale',18,dim)
text(618,556,'Spiel ist für beide Teile mit 0,60 angesetzt.',18,dim)
rule(618,587,1192,587)
text(618,630,'Montage',23,ink,700)
text(618,673,'Die obere Hülse gleitet von oben über den Hals.',18,ink)
text(618,702,'Die untere Hülse wird vom Boden aus aufgeschoben.',18,ink)
text(618,745,'Klemmung und Kantenfinish sind noch offen.',18,dim)
text(618,807,'Vor der Fertigung am Original nachmessen.',17,dim,700)
add('</svg>')
(g.OUT / 'section.svg').write_text('\n'.join(out)+'\n',encoding='utf-8')
