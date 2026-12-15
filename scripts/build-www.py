# Przerabia wersję z Claude (index.html) na wersję aplikacji: lokalne fonty, PWA, natywny głos i blokada ekranu.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:80],s.count(a));s=s.replace(a,b)
i=s.index('<meta name="claude:search"');j=s.index('display=swap" rel="stylesheet">')+len('display=swap" rel="stylesheet">')
s=s[:i]+'''<link rel="stylesheet" href="fonts/fonts.css">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icons/icon-180.png">
<link rel="icon" type="image/png" href="icons/icon-192.png">
<meta name="apple-mobile-web-app-title" content="Darter">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="mobile-web-app-capable" content="yes">'''+s[j:]
R('<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">','<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover,user-scalable=no">')
R("function say(t){if(SND<2||!t||!('speechSynthesis' in window))return;",
"""const CAP=window.Capacitor&&window.Capacitor.isNativePlatform&&window.Capacitor.isNativePlatform()?window.Capacitor:null;
const NTTS=CAP?CAP.registerPlugin('TextToSpeech'):null,NAWAKE=CAP?CAP.registerPlugin('KeepAwake'):null;
if(CAP){try{CAP.registerPlugin('StatusBar').setStyle({style:'DARK'}).catch(()=>{});CAP.registerPlugin('StatusBar').setBackgroundColor({color:'#12291f'}).catch(()=>{})}catch(e){}}
function say(t){if(SND<2||!t)return;if(NTTS){try{NTTS.stop().catch(()=>{}).finally(()=>NTTS.speak({text:t,lang:'pl-PL',rate:1.0,pitch:1.0,volume:1.0,category:'playback'}).catch(()=>{}))}catch(e){}return}if(!('speechSynthesis' in window))return;""")
R("try{speechSynthesis.cancel()}catch(x){}","try{if(NTTS)NTTS.stop();else speechSynthesis.cancel()}catch(x){}")
R("async function wake(){try{","async function wake(){if(NAWAKE){try{await NAWAKE.keepAwake()}catch(e){}return}try{")
R("route();\ncloudInit();","route();\ncloudInit();\nif(!CAP&&'serviceWorker' in navigator&&location.protocol=='https:')navigator.serviceWorker.register('sw.js').catch(()=>{});")
R("'Dane są zapisane w tej przeglądarce. Skopiuj kopię, żeby przenieść je na inne urządzenie.'","'Dane są zapisane na tym urządzeniu. Skopiuj kopię, żeby przenieść je na inny telefon albo zabezpieczyć przed usunięciem aplikacji.'")
open(dst,'w',encoding='utf-8').write(s)
print('www/index.html gotowy')
