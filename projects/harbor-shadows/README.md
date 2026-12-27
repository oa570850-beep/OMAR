# ظلال المرفأ

لعبة تصويب من منظور الشخص الأول تعمل في المتصفح (Three.js r128، بلا خطوة بناء). الأسلحة والخرائط والأصوات مولّدة برمجيًا، والجنود وخامات الجدران من مصادر حرة مذكورة أدناه.

- التشغيل: `python3 -m http.server` داخل هذا المجلد ثم فتح `http://localhost:8000`.
- `js/data.js` الأسلحة والأطوار والموازنة والحفظ، `js/world.js` الخرائط والتصادم والملاحة، `js/models.js` النماذج، `js/game.js` منطق اللعب والخصوم، `js/ui.js` الواجهة والإدخال، `js/audio.js` الأصوات.
- `js/campaign.js` الحملة: ثماني مراحل بأهداف ونقاط حفظ وحوار، والتخفي، والطقس. المرحلة قائمة خطوات (`go` و`clear` و`use` و`hold` و`live` و`wreck` و`tank` و`boss`)، وصورها في `assets/camp`.
- `js/gfx.js` الخامات الفيزيائية والظلال والمعالجة اللونية والجنود المتحركون. `assets/bake-soldier.mjs` هو السكربت الذي أنتج نموذج الجندي، والنموذج محفوظ بصيغة base64 في `assets/soldier.js`.
- `js/neon.js`: الليل الماطر: انعكاس الأرض المبتلة، المطر، الغرف خلف النوافذ، لافتات النيون وأضواؤها، ظلال التلامس
- `js/machines.js` القطار والجسر والرافعات والسفينة وأنواع آلات الحصار، وكل ما يتحرك منها. `js/pad.js` أذرع التحكم (التخطيط القياسي في المتصفح).

## التراخيص

- الجنود: بيانات MakeHuman بترخيص CC0 عبر حزمة ara3d (MIT). بعض الحركات من CMU Graphics Lab Motion Capture Database:
  The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217.
- خامات `assets/tex`: من Poly Haven بترخيص CC0 (الطوب والخرسانة والجص والخشب والأرضية) عبر حزمة fitout-assets.
- `vendor/`: من Three.js r128 (MIT).
