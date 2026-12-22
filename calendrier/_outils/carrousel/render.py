import sys, re, html, base64, asyncio
sys.path.insert(0, '/tmp/gen')
import os, importlib
POSTS = importlib.import_module(os.environ.get('CONTENT','content')).POSTS
from pano import build
from playwright.async_api import async_playwright
OUT = sys.argv[1]
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
BG = b64('/tmp/gen/bg.webp'); BGL = b64('/tmp/gen/bgl.webp'); FONT = b64('/tmp/gen/jost.woff2')
def hl(s):
    t=re.sub(r'(\S*[-–]\S*)', r'<span style="white-space:nowrap">\1</span>', html.escape(s))
    return re.sub(r'\*(.+?)\*', r'<em>\1</em>', t)
BEAT = '<svg class="beat" viewBox="0 0 300 60"><polyline points="0,34 120,34 138,34 150,6 164,56 176,22 186,34 300,34" fill="none" stroke="#d5f78a" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/></svg>'
CSS = f"""
@font-face{{font-family:Jost;src:url(data:font/woff2;base64,{FONT}) format('woff2');font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;font-family:Jost;color:#f4f1e6;background:#06140c;overflow:hidden}}
.s{{position:relative;width:1080px;height:1350px;padding:64px 72px}}
.bg{{position:absolute!important;inset:0;background:linear-gradient(180deg,rgba(4,14,8,.55),rgba(4,14,8,.15) 40%,rgba(4,14,8,.55)),url(data:image/webp;base64,{BG}) center/cover}}
.light .bg{{background:linear-gradient(180deg,rgba(255,255,255,.35),rgba(255,255,255,0) 40%,rgba(255,255,255,.3)),url(data:image/webp;base64,{BGL}) center/cover}}
.pano{{position:absolute!important;top:0;width:7560px;height:1350px}}
.s>*{{position:relative}}
.light{{color:#0b2a17}}
.light em{{color:#0b2a17;background:linear-gradient(transparent 58%,#d5f78a 58%,#d5f78a 92%,transparent 92%)}}
.light .kn{{background:#0b2a17;color:#d5f78a}}
.light .ft{{color:rgba(11,42,23,.75)}}
.light .arr{{background:#0b2a17;color:#d5f78a}}
.light .glass{{background:rgba(255,255,255,.6);border-color:rgba(255,255,255,.9);box-shadow:0 14px 40px rgba(20,60,20,.12)}}
.light .beat polyline{{stroke:#2f6b1f}}
.light .beat{{filter:none}}
.light .big,.light .kwb{{color:#0b2a17;text-shadow:none}}
.light .big:after,.light .kwb:after{{content:'';display:block;width:180px;height:14px;border-radius:9px;background:#d5f78a;margin-top:14px}}
.light .num{{-webkit-text-stroke:3px #0b2a17}}
.light .li i{{background:#0b2a17;color:#d5f78a}}
.light .meta .date,.light .srcl,.light .link small{{color:rgba(11,42,23,.7)}}
.light .ghost{{border-color:#0b2a17}}
.light .brand b{{text-shadow:none}}
.light .cs{{color:#2f6b1f}}
.light .photo{{border-color:#fff;box-shadow:0 20px 50px rgba(20,60,20,.25)}}
.hd{{display:flex;justify-content:space-between;align-items:center}}
.logo{{display:flex;align-items:center;gap:16px;font-weight:700;font-size:30px;letter-spacing:.5px}}
.kn{{width:54px;height:54px;border-radius:14px;background:#d5f78a;color:#0b2a17;display:grid;place-items:center;font-weight:700;font-size:22px}}
.pill{{display:inline-flex;align-items:center;gap:10px;background:#d5f78a;color:#0b2a17;border-radius:99px;padding:10px 24px;font-weight:600;font-size:26px}}
.dot{{width:16px;height:16px;border-radius:50%;background:#f0443a;box-shadow:0 0 10px #f0443a}}
.ghost{{display:inline-flex;align-items:center;border:2px solid rgba(244,241,230,.8);border-radius:99px;padding:9px 24px;font-weight:600;font-size:24px}}
em{{font-style:normal;color:#d5f78a}}
.ft{{position:absolute;left:110px;right:110px;bottom:40px;display:flex;justify-content:space-between;align-items:center;font-size:22px;color:rgba(244,241,230,.8)}}
.ft .r{{display:flex;align-items:center;gap:26px}}
.arr{{width:62px;height:62px;border-radius:50%;background:#d5f78a;color:#0b2a17;display:grid;place-items:center;font-size:30px;font-weight:700}}
.glass{{background:rgba(255,255,255,.08);border:1.5px solid rgba(255,255,255,.22);border-radius:30px;backdrop-filter:blur(14px);padding:34px 38px;font-size:34px;line-height:1.42;font-weight:400}}
.beat{{width:300px;height:60px;filter:drop-shadow(0 0 10px rgba(213,247,138,.8))}}
.meta{{display:flex;align-items:center;gap:20px;margin-top:40px}}
.meta .pill{{font-size:21px;letter-spacing:2px;padding:9px 20px}}
.meta .date{{font-size:22px;letter-spacing:3px;color:rgba(244,241,230,.75);font-weight:500}}
/* cover */
.brand{{display:flex;align-items:center;gap:22px;margin-top:44px}}
.brand b{{font-size:148px;font-weight:800;line-height:.9;letter-spacing:-2px;text-shadow:0 0 40px rgba(213,247,138,.35)}}
.brand .beat{{width:330px;height:80px}}
.ct{{font-size:92px;font-weight:800;line-height:.98;text-transform:uppercase;margin-top:30px;letter-spacing:-.5px}}
.cs{{font-size:34px;font-weight:600;color:#d5f78a;margin-top:18px}}
.photo{{position:absolute;left:72px;right:72px;bottom:150px;height:390px;border-radius:32px;overflow:hidden;border:3px solid rgba(213,247,138,.75);box-shadow:0 0 40px rgba(213,247,138,.25),0 20px 50px rgba(0,0,0,.5)}}
.photo img{{width:100%;height:100%;object-fit:cover}}
.photo .src{{position:absolute;top:18px;right:18px;background:rgba(6,20,12,.85);color:#f4f1e6;border-radius:99px;padding:8px 20px;font-size:21px;font-weight:600}}
.photo .fl{{position:absolute;bottom:18px;left:18px;font-size:21px;padding:7px 20px}}
/* stat */
.big{{font-size:200px;font-weight:800;line-height:.95;color:#d5f78a;letter-spacing:-4px;margin-top:150px;text-shadow:0 0 50px rgba(213,247,138,.3)}}
.big.m{{font-size:150px}}
.lab{{font-size:32px;letter-spacing:5px;font-weight:600;margin-top:18px}}
.stm{{font-size:50px;font-weight:700;line-height:1.1;margin:34px 0 36px}}
.num{{font-size:190px;font-weight:700;line-height:1;color:transparent;-webkit-text-stroke:3px #d5f78a;margin-top:110px}}
.tt{{font-size:84px;font-weight:800;line-height:1;text-transform:uppercase;margin:30px 0 44px;letter-spacing:-.5px}}
.li{{display:flex;gap:26px;align-items:center;margin-bottom:22px;padding:28px 34px}}
.li i{{font-style:normal;flex:none;width:60px;height:60px;border-radius:50%;background:#d5f78a;color:#0b2a17;display:grid;place-items:center;font-weight:700;font-size:28px}}
.kw{{font-size:60px;font-weight:700;margin-top:150px}}
.kwb{{font-size:170px;font-weight:800;line-height:.95;color:#d5f78a;letter-spacing:-3px;text-shadow:0 0 50px rgba(213,247,138,.35);word-break:break-word}}
.kwb.m{{font-size:130px}}
.link{{display:flex;justify-content:space-between;align-items:center;margin-top:34px}}
.link small{{display:block;font-size:19px;letter-spacing:3px;color:rgba(244,241,230,.7);margin-bottom:6px}}
.link b{{font-size:40px;font-weight:600}}

.run{{position:absolute!important;left:0;top:1150px;width:1080px;height:180px}}
.run .orb{{fill:rgba(213,247,138,.16);stroke:#d5f78a;stroke-width:3;filter:drop-shadow(0 0 18px rgba(213,247,138,.8))}}
.run .core{{fill:#f0443a;filter:drop-shadow(0 0 10px #f0443a)}}
.light .run .orb{{fill:rgba(255,255,255,.55);stroke:#2f6b1f;filter:drop-shadow(0 6px 18px rgba(20,60,20,.25))}}
.punch .run .orb{{fill:rgba(255,255,255,.35);stroke:#0b2a17;filter:none}}
.run polyline{{stroke:#d5f78a;filter:drop-shadow(0 0 8px rgba(213,247,138,.9))}}
.light .run polyline{{stroke:#2f6b1f;filter:none}}
.punch .run polyline{{stroke:#0b2a17;filter:none}}
.big{{white-space:nowrap}}
.big.xl{{font-size:330px;letter-spacing:-12px;margin-top:110px;margin-left:-14px}}
.big.l{{font-size:240px;letter-spacing:-8px}}
.bottom{{position:absolute!important;left:72px;right:72px;bottom:210px}}
.lis .li:nth-child(2){{margin-left:60px}}
.lis .li:nth-child(3){{margin-left:120px}}
.li{{font-size:36px}}
.punch{{color:#0b2a17}}
.punch .bg{{background:radial-gradient(circle at 80% 15%,#eaffb8,#d5f78a 45%,#b9e86a)!important;transform:none}}
.punch em{{color:#0b2a17;background:none;text-decoration:underline;text-decoration-thickness:10px;text-underline-offset:10px}}
.punch .kn,.punch .arr{{background:#0b2a17;color:#d5f78a}}
.punch .hd .pill{{background:#0b2a17;color:#d5f78a}}
.punch .ft{{color:#0b2a17}}
.pt{{font-size:124px;font-weight:800;line-height:.95;text-transform:uppercase;letter-spacing:-2px;margin-top:190px}}
.pn{{font-size:40px;font-weight:500;line-height:1.35;margin-top:50px;max-width:860px}}
.srcl{{font-size:22px;color:rgba(244,241,230,.75);margin-top:30px}}
"""
def page(body, i, n, extra=''):
    th = 'light' if (i + P['k']) % 2 == 0 else 'dark'
    if extra: th = extra
    fl = 'flip' if ((i + P['k']) // 2) % 2 else ''
    return f"""<html><head><style>{CSS}</style></head><body><div class="s {th}"><div class="pano" style="left:-{(i-1)*1080}px">{P['svg']}</div>
<div class="hd"><div class="logo"><div class="kn">KN</div>KOH NOMAD</div><div class="pill"><span class="dot"></span>Pulse</div></div>
{body}
{run(i)}
<div class="ft"><span>koh-nomad.app/pulse</span><span class="r">{i}/{n}{'<span class="arr">→</span>' if i<n else ''}</span></div>
</div></body></html>"""
P={'k':1}
def run(i):
    n=P['n']; W=1080
    pts=["-20,30"]
    for b in range(1,n):
        x=b*W
        pts+= [f"{x-60},30",f"{x-34},-34",f"{x-8},84",f"{x+16},-8",f"{x+40},30"]
    # extra small beat mid-slide
    pts.sort(key=lambda p: float(p.split(',')[0]))
    mids=[]
    for k in range(n):
        m=k*W+300+((k*263)%420)
        mids+=[f"{m},30",f"{m+12},12",f"{m+24},46",f"{m+34},30"]
    allp=sorted(pts+mids+[f"{n*W+20},30"],key=lambda p: float(p.split(',')[0]))
    off=(i-1)*W
    orbs=''.join(f'<circle cx="{b*W}" cy="30" r="78" class="orb"/><circle cx="{b*W}" cy="30" r="12" class="core"/>' for b in range(1,n))
    return f'<svg class="run" viewBox="{off} -60 1080 180">{orbs}<polyline points="{" ".join(allp)}" fill="none" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/></svg>'
def slides(p):
    n = len(p['slides'])+2; out=[]; P['n']=n
    th=['punch' if i==5 else ('light' if (i+P['k'])%2==0 else 'dark') for i in range(1,n+1)]
    P['svg']=build(th, P['k'])
    t, sub = p['cover']
    img = b64(f"/tmp/gen/photo-{p['slug']}.jpg")
    out.append(page(f"""<div class="meta"><span class="pill">{p['tag']}</span><span class="date">{p.get('date','13 DEC 2026')}</span></div>
<div class="brand"><b>PULSE</b>{BEAT}</div><div class="ct">{hl(t)}</div><div class="cs">{html.escape(sub)}</div>
<div class="photo"><img src="data:image/jpeg;base64,{img}"><span class="src">Source: {html.escape(p['srcpill'])}</span><span class="pill fl">Flash</span></div>""",1,n))
    for k,s in enumerate(p['slides'], start=2):
        if s[0]=='stat':
            _,big,lab,stm,note=s
            out.append(page(f"""<div class="big {'xl' if len(big)<=3 else 'l' if len(big)<=4 else '' if len(big)<=6 else 'm'}">{html.escape(big)}</div><div class="lab">{html.escape(lab)}</div>
<div style="margin-top:40px">{BEAT}</div><div class="stm">{hl(stm)}</div><div class="glass">{html.escape(note)}</div>""",k,n))
        elif s[0]=='text' and k==5:
            out.append(page(f"""<div class="pt">{hl(s[1])}</div><div class="pn">{html.escape(s[2])}</div>""",k,n,'punch'))
        elif s[0]=='text':
            out.append(page(f"""<div class="num">{k:02d}</div><div class="bottom"><div class="tt">{hl(s[1])}</div><div class="glass">{html.escape(s[2])}</div></div>""",k,n))
        else:
            items=''.join(f'<div class="glass li"><i>{j}</i><span>{html.escape(x)}</span></div>' for j,x in enumerate(s[2],1))
            out.append(page(f"""<div style="margin-top:120px">{BEAT}</div><div class="tt">{hl(s[1])}</div><div class="lis">{items}</div>""",k,n))
    out.append(page(f"""<div class="kw">{p.get('kw_label','Comment')}</div><div class="kwb{' m' if len(p['kw'])>6 else ''}">{p['kw'] if p.get('kw_label') else '“'+p['kw']+'”'}</div>
<div class="stm" style="font-size:44px;margin:30px 0 40px">{html.escape(p['cta'])}</div>
<div class="glass"><div class="link"><div><small>LINK IN BIO</small><b>{p.get('url','koh-nomad.app/pulse')}</b></div><span class="arr">↗</span></div></div>
<div class="meta" style="margin-top:30px"><span class="pill">{p.get('pill','Free · No account needed')}</span><span class="ghost">Save · Share</span></div>
<div class="srcl">Source: {html.escape(p['src'])}</div>""",n,n))
    return out
async def main():
    only = sys.argv[2:] 
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = await b.new_page(viewport={'width':1080,'height':1350})
        import os
        for k,p in enumerate(POSTS):
            P['k']=1+k
            if only and p['slug'] not in only: continue
            d=f"{OUT}/{p['slug']}"; os.makedirs(d,exist_ok=True)
            for i,h in enumerate(slides(p),1):
                await pg.set_content(h); await pg.wait_for_timeout(150)
                await pg.screenshot(path=f"{d}/slide-{i:02d}.jpg", type='jpeg', quality=92)
        await b.close()
asyncio.run(main())
