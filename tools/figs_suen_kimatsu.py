"""数演 期末過去問ページの図。md の［図：…］を、同じ内容の SVG に置き換える。使い方: python3 figs_suen_kimatsu.py 年度 page.html"""
import sys,re,html
from math import sin,cos,sqrt,pi,asin
def fr(f,a,b,n=60): return [f(a+(b-a)*i/n) for i in range(n+1)]
class G:
    def __init__(s,x0,x1,y0,y1,w=300,h=None):
        s.b=(x0,x1,y0,y1); s.k=w/(x1-x0); s.ky=(h/(y1-y0)) if h else s.k; s.w=w; s.h=h or w*(y1-y0)/(x1-x0); s.o=[]
    def p(s,x,y): return (round((x-s.b[0])*s.k+34,1),round((s.b[3]-y)*s.ky+22,1))
    def path(s,P,c,close=False): s.o.append('<path d="M'+'L'.join('%s,%s'%s.p(*q) for q in P)+('Z' if close else '')+f'" {c}/>')
    def fill(s,P): s.path(P,'fill="var(--accent)" fill-opacity=".2" stroke="none"',True)
    def cur(s,P): s.path(P,'fill="none" stroke="var(--accent)" stroke-width="2"')
    def dash(s,P): s.path(P,'fill="none" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="4 4"')
    def pt(s,x,y,t,dx=7,dy=-7,a='start'):
        q=s.p(x,y); s.o.append(f'<circle cx="{q[0]}" cy="{q[1]}" r="3.5" fill="var(--fg)"/>'); s.tx(x,y,t,dx,dy,a)
    def tx(s,x,y,t,dx=0,dy=0,a='start'): q=s.p(x,y); s.o.append(f'<text x="{q[0]+dx}" y="{q[1]+dy}" text-anchor="{a}">{t}</text>')
    def svg(s,cap):
        x0,x1,y0,y1=s.b; A,B=s.p(x0,0),s.p(x1,0); C,D=s.p(0,y0),s.p(0,y1); st='stroke="var(--muted)" stroke-width="1.2"'
        ax=f'<path d="M{A[0]-8},{A[1]}H{B[0]+16}M{C[0]},{C[1]+8}V{D[1]-14}" {st} fill="none"/><path d="M{B[0]+16},{A[1]}l-7,-3.5v7zM{C[0]},{D[1]-14}l-3.5,7h7z" fill="var(--muted)"/><text x="{B[0]+20}" y="{A[1]+5}">x</text><text x="{C[0]+7}" y="{D[1]-6}">y</text>'
        W,H=round(s.w+86),round(s.h+56)
        return f'<figure class="fig"><svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{html.escape(cap)}" style="max-width:100%;height:auto;font:15px Times,Cambria,serif" fill="var(--fg)">'+''.join(s.o)+ax+'</svg></figure>'
arc=lambda cx,cy,r,a,b:fr(lambda t:(cx+r*cos(t),cy+r*sin(t)),a,b)
def figs(y):
    F=[]
    if y==2020:
        g=G(0,1,0,1,230); P=fr(lambda x:(x,x*x),0,1); g.fill([(0,0),(1,0)]+P[::-1]); g.path([(0,0),(1,0),(1,1),(0,1)],'fill="none" stroke="var(--muted)" stroke-width="1.2"',True); g.cur(P); g.tx(.62,.14,'min = y',a='middle'); g.tx(.36,.62,'min = x²',a='middle'); g.tx(1,0,'1',0,17,'middle'); g.tx(0,1,'1',-8,5,'end'); g.tx(.8,.66,'y = x²',-8,-4,'end'); F.append(g)
        g=G(0,5*pi/6,0,1,300,190); P=fr(lambda x:(x,sin(x)),0,5*pi/6); g.fill(P); g.cur(P); g.cur([(0,0),(5*pi/6,.5)]); g.dash([(0,.5),(5*pi/6,.5)]); g.pt(5*pi/6,.5,'(5π/6, 1/2)',8,18,'middle'); g.pt(pi/2,1,'(π/2, 1)',8,-6); g.tx(0,.5,'1/2',-3,-5,'end'); g.tx(2.25,sin(2.25),'y = sin x',8,-4); g.tx(1.2,.72/pi,'y = 3x/(5π)',14,20); F.append(g)
        g=G(0,2.5,0,2.5,240); g.fill(arc(1,1,sqrt(2),-pi/4,3*pi/4)+arc(0,0,1,pi/2,0)); c=arc(1,1,sqrt(2),-pi/4,3*pi/4); g.cur(c); g.cur(arc(0,0,1,0,pi/2)); g.pt(1,1,'(1, 1)'); g.tx(1,0,'1',0,17,'middle'); g.tx(2,0,'2',0,17,'middle'); g.tx(0,1,'1',-8,5,'end'); g.tx(0,2,'2',-8,5,'end'); F.append(g)
    if y==2021:
        r=sqrt(6); a=asin(2/r); g=G(0,1.9,0,r,240); P=fr(lambda x:(x,x*x),0,sqrt(2)); g.fill(P+arc(0,0,r,a,pi/2)); g.cur(P); g.cur(arc(0,0,r,a,pi/2)); g.dash([(0,2),(sqrt(2),2)]); g.pt(sqrt(2),2,'(√2, 2)',8,4); g.pt(0,r,'√6',-8,5,'end'); g.tx(0,2,'2',-8,5,'end'); g.tx(1,1,'y = x²',9,6); g.tx(.8,sqrt(6-.64),'x² + y² = 6',6,-9); F.append(g)
    if y==2022:
        g=G(0,4,0,2,320); P=fr(lambda x:(x,sqrt(x)),1,4); g.fill(P+[(2,2),(1,1)]); g.cur(P); g.cur([(1,1),(2,2)]); g.cur([(2,2),(4,2)]); g.dash([(2,2),(2,0)]); g.pt(1,1,'(1, 1)',-8,4,'end'); g.pt(2,2,'(2, 2)',0,-9,'middle'); g.pt(4,2,'(4, 2)',0,-9,'middle'); g.tx(2,0,'2',0,17,'middle'); g.tx(1.45,1.45,'y = x',-9,0,'end'); g.tx(2.9,sqrt(2.9),'y = √x',6,20); F.append(g)
    if y==2023:
        g=G(-1.15,1.15,-1.15,1.15,230); g.fill(arc(0,0,1,3*pi/4,7*pi/4)); g.path(arc(0,0,1,0,2*pi),'fill="none" stroke="var(--muted)" stroke-width="1.4"'); g.cur(arc(0,0,1,3*pi/4,7*pi/4)); g.cur([(-1.05,1.05),(1.05,-1.05)]); g.tx(-1,1,'y = −x',14,2); g.tx(1,0,'1',7,16); g.tx(0,-1,'−1',6,17); F.append(g)
        g=G(0,9,-6,3,270); P=fr(lambda t:(t*t,t),0,3); g.fill([(0,-6),(9,3)]+P[::-1]); g.cur(P); g.cur([(0,-6),(9,3)]); g.dash([(0,0),(6,0)]); g.pt(0,-6,'(0, −6)',9,5); g.pt(0,0,'O',-8,5,'end'); g.pt(9,3,'(9, 3)',-4,-9,'middle'); g.tx(4,2,'y = √x',-4,-10,'end'); g.tx(3.6,-2.4,'y = x − 6',10,8); F.append(g)
    if y==2024:
        g=G(-1,2,0,1,330); g.fill(arc(1,0,1,0,2*pi/3)+arc(0,0,1,pi/3,0)); g.cur(arc(0,0,1,0,pi)); g.cur(arc(1,0,1,0,pi)); q=(.5,sqrt(3)/2); g.dash([(0,0),q]); g.path(arc(0,0,.2,0,pi/3),'fill="none" stroke="var(--fg)" stroke-width="1.2"'); g.tx(.2,.1,'π/3',6,2); g.pt(*q,'(1/2, √3/2)',2,-23); g.tx(0,0,'O',0,17,'middle'); g.tx(1,0,'1',0,17,'middle'); g.tx(2,0,'2',0,17,'middle'); g.tx(-1,0,'−1',0,17,'middle'); F.append(g)
    if y==2025:
        g=G(0,6,0,2,320); P=fr(lambda t:(t*t,t),0,2); g.fill(P+[(6,0)]); g.cur(P); g.cur([(4,2),(6,0)]); g.dash([(4,2),(4,0)]); g.pt(4,2,'(4, 2)',0,-9,'middle'); g.pt(6,0,'6',-2,19,'middle'); g.tx(4,0,'4',0,17,'middle'); g.tx(1.6,sqrt(1.6),'y = √x',-6,-10,'middle'); g.tx(5,1,'y = 6 − x',8,-4); F.append(g)
        g=G(0,1.4,0,2,190); P=fr(lambda x:(x,x*x),0,1); g.fill(P+[(0,2)]); g.cur(P); g.cur([(0,2),(1,1)]); g.pt(0,0,'O',-8,14,'end'); g.pt(0,2,'2',-8,5,'end'); g.pt(1,1,'(1, 1)',9,5); g.tx(.55,1.45,'y = 2 − x',8,-3); g.tx(.6,.36,'y = x²',10,8); F.append(g)
    return F
if __name__=='__main__':
    y,f=int(sys.argv[1]),sys.argv[2]; t=open(f).read(); F=figs(y); N=len(re.findall(r'<p class="imgnote">［図：',t))
    if N!=len(F): sys.exit(f'図の数が合わない {N} {len(F)}')
    it=iter(F); t=re.sub(r'<p class="imgnote">［図：(.*?)］</p>',lambda m:next(it).svg(html.unescape(m[1])),t); open(f,'w').write(t); print('図',N)
