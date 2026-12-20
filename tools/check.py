"""SEO self-check of ./dist. Usage: python3 tools/check.py"""
import os,re,json,sys,html
from html.parser import HTMLParser
D=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"dist")
pages={}
for r,_,fs in os.walk(D):
    for f in fs:
        if f.endswith(".html"):
            p=os.path.join(r,f); u="/"+os.path.relpath(p,D).replace("index.html","").replace("\\","/")
            pages[u]=open(p).read()
class P(HTMLParser):
    def __init__(s): super().__init__(); s.links=[]; s.h1=0; s.imgs=[]; s.ids=set(); s.h=[]; s.cur=None; s.ld=[]; s.in_ld=False; s.meta={}; s.canon=[]; s.title=""; s.in_t=False
    def handle_starttag(s,t,a):
        a=dict(a)
        if "id" in a: s.ids.add(a["id"])
        if t=="a" and a.get("href"): s.links.append(a["href"])
        if t=="h1": s.h1+=1
        if t in("h1","h2","h3"): s.h.append(int(t[1]))
        if t=="img": s.imgs.append(a)
        if t=="meta" and a.get("name"): s.meta[a["name"]]=a.get("content","")
        if t=="link" and a.get("rel")=="canonical": s.canon.append(a["href"])
        if t=="script" and a.get("type")=="application/ld+json": s.in_ld=True
        if t=="title": s.in_t=True
    def handle_endtag(s,t):
        if t=="script": s.in_ld=False
        if t=="title": s.in_t=False
    def handle_data(s,d):
        if s.in_ld: s.ld.append(d)
        if s.in_t: s.title+=d
bad=0; inbound={u:0 for u in pages}
def fail(m):
    global bad; bad+=1; print("FAIL",m)
for u,h in pages.items():
    p=P(); p.feed(h)
    if p.h1!=1: fail(f"{u}: h1 count {p.h1}")
    if not p.title.strip() or len(p.title)>60: fail(f"{u}: title {len(p.title)}")
    d=p.meta.get("description","")
    if not(70<=len(d)<=165): fail(f"{u}: description len {len(d)}")
    if "noindex" in p.meta.get("robots","") or "nofollow" in p.meta.get("robots",""): fail(f"{u}: noindex/nofollow")
    if u!="/404.html" and len(p.canon)!=1: fail(f"{u}: canonical count {len(p.canon)}")
    for i in p.imgs:
        if not i.get("alt","").strip(): fail(f"{u}: img without alt {i.get('src')}")
        if not(i.get("width") and i.get("height")): fail(f"{u}: img without dimensions {i.get('src')}")
        if not i["src"].endswith(".webp"): fail(f"{u}: non-webp img {i['src']}")
    # heading order
    last=1
    for lv in p.h:
        if lv>last+1: fail(f"{u}: heading jump h{last}->h{lv}")
        last=lv
    for b in p.ld:
        try: json.loads(b)
        except Exception as e: fail(f"{u}: bad JSON-LD {e}")
    if not p.ld: fail(f"{u}: no JSON-LD")
    for l in p.links:
        if re.match(r"(https?:|tel:|mailto:)",l): continue
        path,_,frag=l.partition("#")
        tgt=path or u
        if tgt.startswith("/"):
            t=tgt if (tgt in pages) else None
            if t is None:
                if os.path.exists(D+tgt) and os.path.isfile(D+tgt): t="file"
                else: fail(f"{u}: broken link {l}"); continue
            if t!="file":
                if t!=u: inbound[t]+=1
                if frag and frag not in (P2:=None or set()):
                    q=P(); q.feed(pages[t])
                    if frag not in q.ids: fail(f"{u}: missing anchor {l}")
for u,n in inbound.items():
    if u!="/" and u!="/404.html" and n==0: fail(f"orphan page {u}")
# assets referenced exist
for u,h in pages.items():
    for m in re.findall(r'(?:src|href)="(/assets/[^"]+)"',h)+re.findall(r'(/assets/img/[\w.-]+) \d+w',h):
        if not os.path.exists(D+m): fail(f"{u}: missing asset {m}")
sm=open(D+"/sitemap.xml").read(); locs=re.findall(r"<loc>(.*?)</loc>",sm)
expected=[u for u in pages if u!="/404.html"]
if len(locs)!=len(expected): fail(f"sitemap has {len(locs)} urls, expected {len(expected)}")
for u in expected:
    if not any(l.endswith(u) for l in locs): fail(f"sitemap missing {u}")
print(f"{len(pages)} pages checked, {bad} problem(s)")
print("inbound links:",{k:v for k,v in sorted(inbound.items())})
sys.exit(1 if bad else 0)
