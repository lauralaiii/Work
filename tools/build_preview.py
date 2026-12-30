import sys
src,shimf,dst=sys.argv[1:4]
s=open(src).read();shim=open(shimf).read()
a=s.index('<script src="https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js">');b=s.index('<script src="config.js"></script>')+len('<script src="config.js"></script>')
s=s[:a]+shim+s[b:]
s=s.replace('<p>用你的 Google 帳號登入<br>','<p style="background:var(--wns);color:var(--wn);border-radius:10px;padding:8px 10px;font-size:14px">🔍 這是預覽版：登入是假的，資料只存在這台裝置。正式版會用你的 Google 帳號，手機電腦都同步，也能真的分享給朋友。</p><p>用你的 Google 帳號登入<br>',1)
for x in ['<link rel="manifest" href="manifest.json">','<link rel="apple-touch-icon" href="icon.png">']:s=s.replace(x,'')
open(dst,'w').write(s);print('ok')
