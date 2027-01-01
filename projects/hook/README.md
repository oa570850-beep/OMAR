# افتتاحية من ثانيتين لكل فيديو
الإعدادات في `hooks.json` (اللقطات، التكبير، الكتابة)، والجمل المنطوقة في `voice/`.
1. `python voices_tr.py 0 مجلد` ثم `python voice.py تسجيل.wav voice/مشروع.wav`
2. `python mix_hook.py` (الصوت)
3. `node hook.js مشروع test` للمعاينة، ثم `node hook.js مشروع` (48 إطارًا)
4. `./join.sh مشروع 19` → `work/مشروع.mp4` (من الإطارات الأصلية، بلا ضغط مزدوج)
