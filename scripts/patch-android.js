// Dopisuje do AndroidManifest.xml wpis potrzebny, żeby głos sędziego (synteza mowy) działał na Androidzie 11+.
const fs = require('fs');
const f = 'android/app/src/main/AndroidManifest.xml';
let x = fs.readFileSync(f, 'utf8');
if (!x.includes('android.intent.action.TTS_SERVICE')) {
  x = x.replace('<application', '<queries>\n        <intent>\n            <action android:name="android.intent.action.TTS_SERVICE" />\n        </intent>\n    </queries>\n\n    <application');
  fs.writeFileSync(f, x);
  console.log('AndroidManifest: dodano TTS_SERVICE');
}
