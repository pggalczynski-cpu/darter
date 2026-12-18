// Dopisuje do AndroidManifest.xml: dostęp do aparatu (kamera przy tarczy) i usługę syntezy mowy (głos sędziego, Android 11+).
const fs = require('fs');
const f = 'android/app/src/main/AndroidManifest.xml';
let x = fs.readFileSync(f, 'utf8');
if (!x.includes('android.permission.CAMERA')) {
  x = x.replace('<application', '<uses-permission android:name="android.permission.CAMERA" />\n    <uses-feature android:name="android.hardware.camera" android:required="false" />\n\n    <application');
  console.log('AndroidManifest: dodano CAMERA');
}
if (!x.includes('android.intent.action.TTS_SERVICE')) {
  x = x.replace('<application', '<queries>\n        <intent>\n            <action android:name="android.intent.action.TTS_SERVICE" />\n        </intent>\n    </queries>\n\n    <application');
  console.log('AndroidManifest: dodano TTS_SERVICE');
}
fs.writeFileSync(f, x);
