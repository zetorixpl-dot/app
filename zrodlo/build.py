import re,json,pathlib
p=pathlib.Path(__file__).parent
src=(p/'app.html').read_text()
title=re.search(r'<title>(.*?)</title>',src).group(1)
body=re.sub(r'<title>.*?</title>\n<meta name="claude:viewport-fit-sides"[^>]*>\n','',src)
head=f'''<!doctype html>
<html lang="pl" class="pwa">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Plan">
<meta name="theme-color" content="#0e1013">
<link rel="manifest" href="manifest.json">
<link rel="apple-touch-icon" href="icon-180.png">
<title>{title}</title>
</head>
<body>
'''
out=p/'dist';out.mkdir(exist_ok=True)
(out/'index.html').write_text(head+body+'\n</body>\n</html>\n')
(out/'manifest.json').write_text(json.dumps({"name":"Plan dnia","short_name":"Plan","start_url":"./","scope":"./","display":"standalone","background_color":"#0e1013","theme_color":"#0e1013","lang":"pl","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"}]},ensure_ascii=False,indent=1))
(out/'sw.js').write_text('''const C='plan-v1';
const FILES=['./','index.html','manifest.json','icon-180.png','icon-192.png','icon-512.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  if(e.request.method!=='GET')return;
  e.respondWith(fetch(e.request).then(r=>{const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true})));
});
''')
for f in ['icon-180.png','icon-192.png','icon-512.png']: (out/f).write_bytes((p/f).read_bytes())
print('ok')
