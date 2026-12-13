import math, random
COL={'light':'#eef4ea','dark':'#06150c','punch':'#d5f78a'}
WAVE={'light':'#5fae2e','dark':'#d5f78a','punch':'#0b2a17'}
GLOW={'light':'#ffffff','dark':'#9be03c','punch':'#ffffff'}
def stops(themes, cmap, W, edge=150, op=None):
    out=[]
    for k,t in enumerate(themes):
        a=(k*1080+(edge if k else 0))/W; b=((k+1)*1080-(edge if k<len(themes)-1 else 0))/W
        o=f' stop-opacity="{op[t]}"' if op else ''
        out.append(f'<stop offset="{a:.4f}" stop-color="{cmap[t]}"{o}/><stop offset="{b:.4f}" stop-color="{cmap[t]}"{o}/>')
    return ''.join(out)
def curve(W, base, A, lam, ph, A2=0, lam2=1, ph2=0):
    pts=[]
    for x in range(-40, W+80, 30):
        y=base+A*math.sin(2*math.pi*x/lam+ph)+A2*math.sin(2*math.pi*x/lam2+ph2)
        pts.append((x,y))
    return pts
def path(pts):
    d=f"M{pts[0][0]},{pts[0][1]:.1f}"
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        d+=f" L{x1},{y1:.1f}"
    return d
def build(themes, seed=1):
    W=1080*len(themes); H=1350; R=random.Random(seed)
    defs=f'''<linearGradient id="bgG" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0">{stops(themes,COL,W)}</linearGradient>
<linearGradient id="wG" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0">{stops(themes,WAVE,W,200)}</linearGradient>
<linearGradient id="fG" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0">{stops(themes,WAVE,W,200,{'light':.10,'dark':.10,'punch':.08})}</linearGradient>
<linearGradient id="gG" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0">{stops(themes,GLOW,W,200)}</linearGradient>
<radialGradient id="bub" cx="35%" cy="30%" r="70%"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".35" stop-color="#fff" stop-opacity=".10"/><stop offset=".85" stop-color="#d5f78a" stop-opacity=".06"/><stop offset="1" stop-color="#fff" stop-opacity=".45"/></radialGradient>
<filter id="blur" x="-10%" y="-50%" width="120%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="blur2"><feGaussianBlur stdDeviation="60"/></filter>'''
    g=[f'<rect width="{W}" height="{H}" fill="url(#bgG)"/>']
    # soft light blobs along the panorama
    for k,t in enumerate(themes):
        cx=k*1080+R.randint(200,880); cy=R.choice([250,900,1100])
        g.append(f'<circle cx="{cx}" cy="{cy}" r="300" fill="url(#wG)" opacity=".18" filter="url(#blur2)"/>')
    # wave bands (continuous across all slides)
    waves=[(980,120,2600,0.3,40,900,1.0,7),(1120,90,3100,1.9,30,700,0.4,5),(1260,70,2200,3.0,20,600,2.0,4),(880,60,3400,0.8,25,800,1.5,3)]
    for base,A,lam,ph,A2,l2,p2,sw in waves:
        top=curve(W,base,A,lam,ph,A2,l2,p2); bot=curve(W,base+150,A*0.8,lam,ph+0.5,A2,l2,p2+0.8)
        band=path(top)+" "+" ".join(f"L{x},{y:.1f}" for x,y in reversed(bot))+" Z"
        g.append(f'<path d="{band}" fill="url(#fG)"/>')
        g.append(f'<path d="{path(top)}" fill="none" stroke="url(#gG)" stroke-width="{sw*3}" opacity=".55" filter="url(#blur)"/>')
        g.append(f'<path d="{path(top)}" fill="none" stroke="url(#wG)" stroke-width="{sw}" opacity=".9"/>')
        g.append(f'<path d="{path(bot)}" fill="none" stroke="url(#wG)" stroke-width="{max(2,sw//2)}" opacity=".45"/>')
    # glass bubbles, several straddling slide edges
    for b in range(1,len(themes)):
        x=b*1080+R.randint(-60,60); y=R.choice([180,260,560,720]); r=R.randint(110,190)
        g.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#bub)" stroke="url(#gG)" stroke-width="2.5" opacity=".9"/>')
        g.append(f'<ellipse cx="{x-r*0.35}" cy="{y-r*0.45}" rx="{r*0.28}" ry="{r*0.12}" fill="#fff" opacity=".45" transform="rotate(-25 {x-r*0.35} {y-r*0.45})"/>')
    for k in range(len(themes)):
        x=k*1080+R.randint(700,1000); y=R.randint(380,820); r=R.randint(36,70)
        g.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#bub)" stroke="url(#gG)" stroke-width="2" opacity=".8"/>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><defs>{defs}</defs>{"".join(g)}</svg>'
