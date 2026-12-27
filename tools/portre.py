#!/usr/bin/env python3
"""Ajanların duran görsellerini üretir: python3 tools/portre.py (playwright ve pillow ister)"""
import base64,functools,http.server,io,os,sys,threading
from PIL import Image
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):
        if s.path=='/_p':
            b=b'<!doctype html><script>window.__portre=1</script><div id=r style="position:relative"><canvas style="width:100%;height:100%"></canvas></div>';s.send_response(200);s.send_header('content-type','text/html');s.end_headers();s.wfile.write(b)
        else:super().do_GET()
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R));threading.Thread(target=sv.serve_forever,daemon=True).start()
os.makedirs(R+'/img/ajan',exist_ok=True)
ids=sys.argv[1:] or 'koordinator surec sektor olcum mimar entegrasyon belge test guvenlik nobet rapor hepsi'.split()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for i in ids:
        w,h=(1100,720) if i=='hepsi' else (560,640)
        g=b.new_page(viewport={'width':1600,'height':900},device_scale_factor=2);g.on('pageerror',lambda e:print('HATA',e));g.goto(f'http://127.0.0.1:{sv.server_port}/_p')
        d=g.evaluate('''async([i,w,h])=>{const r=document.getElementById('r');r.style.width=w+'px';r.style.height=h+'px';const m=await import('/js/sahne.js?'+Math.random());const s=m.portre(r,i);s.draw(0);return s.canvas.toDataURL('image/png')}''',[i,w,h])
        im=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA')
        if i=='hepsi':im=im.resize((w,h),Image.LANCZOS)
        else:
            im=im.crop(im.getbbox());k=min((w-24)/im.width,(h-24)/im.height);im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS);c=Image.new('RGBA',(w,h));c.paste(im,((w-im.width)//2,h-12-im.height));im=c
        im.save(f'{R}/img/ajan/{i}.webp',quality=86,method=6,alpha_quality=90);print(i,im.getbbox(),os.path.getsize(f'{R}/img/ajan/{i}.webp')//1024,'KB');g.close()
