"""Convert/resize source PNGs into WebP (+ favicons, OG image). Run: python3 tools/make_images.py"""
import os
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC=f"{ROOT}/src/assets"; OUT=f"{ROOT}/src/img"; os.makedirs(OUT,exist_ok=True)
def webp(im,name,w,q=80):
    h=round(im.height*w/im.width); r=im.resize((w,h),Image.LANCZOS)
    r.save(f"{OUT}/{name}.webp","WEBP",quality=q,method=6); print(name,w,h,os.path.getsize(f"{OUT}/{name}.webp")//1024,"KB")
logo=Image.open(f"{SRC}/mairaj-tech-logo.png").convert("RGBA")
for w in (515,768,1030): webp(logo,f"mairaj-tech-logo-{w}",w,78)
webp(logo,"mairaj-tech-logo-footer",260,82)
mark=Image.open(f"{SRC}/mairaj-tech-header-logo.png").convert("RGBA")
bb=mark.split()[3].getbbox(); pad=12
mark=mark.crop((bb[0]-pad,bb[1]-pad,bb[2]+pad,bb[3]+pad))
for w in (200,400): webp(mark,f"mairaj-tech-mark-{w}",w,85)
for i in (1,2,3):
    im=Image.open(f"{SRC}/machine-erp-dashboard-{i}.png").convert("RGB")
    for w in (640,1280): webp(im,f"machine-erp-dashboard-{i}-{w}",w,78)
# favicons / OG (PNG/ICO needed: social crawlers and browsers do not all accept WebP here)
fav=mark.copy(); side=max(fav.size); sq=Image.new("RGBA",(side,side),(0,0,0,0)); sq.paste(fav,((side-fav.width)//2,(side-fav.height)//2),fav)
for n,s in (("favicon-32",32),("favicon-192",192),("apple-touch-icon",180)):
    bg=Image.new("RGBA",(s,s),(6,17,39,255) if n=="apple-touch-icon" else (0,0,0,0))
    t=sq.resize((int(s*.86),int(s*.86)),Image.LANCZOS); bg.alpha_composite(t,((s-t.width)//2,(s-t.height)//2)); bg.save(f"{OUT}/{n}.png",optimize=True)
sq.resize((48,48),Image.LANCZOS).save(f"{OUT}/favicon.ico",sizes=[(16,16),(32,32),(48,48)])
og=Image.new("RGB",(1200,630),(6,17,39)); lg=logo.copy(); lg.thumbnail((900,560)); og.paste(lg,((1200-lg.width)//2,(630-lg.height)//2),lg)
og.save(f"{OUT}/og-image.png",optimize=True); print("og",os.path.getsize(f"{OUT}/og-image.png")//1024,"KB")
