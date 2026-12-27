// ===== لكل حيوان مشكلة خاصة وعلاج من ثلاث خطوات =====
// at: [س، ص، العرض، الميل] بإحداثيات الشخصية (vb أو ٤٤٠). draw(a,b,c): تقدم الخطوات الثلاث من ٠ إلى ١، في إطار محلي عرض العضو فيه ٦٠
// step: [أيقونة، اسم، شرح، ثوانٍ، كلام الحيوان]
const lerp = (a, b, t) => a + (b - a) * t;
const red = (o, rx = 26, ry = 22) => `<ellipse rx="${rx}" ry="${ry}" fill="#ff6f6f" opacity="${o}"/>`;
const op = (o, s) => o <= 0 ? '' : `<g opacity="${o}">${s}</g>`;
const at = (x, y, k, s, r = 0) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${k})">${s}</g>`;
const germ = (x, y, k = 1) => at(x, y, k, `<path d="M0 -15 V-10 M13 -8 L9 -5 M13 8 L9 5 M0 15 V10 M-13 8 L-9 5 M-13 -8 L-9 -5" stroke="#3f7d2c" stroke-width="4" stroke-linecap="round"/><circle r="10" fill="#8ed655" stroke="#3f7d2c" stroke-width="3"/><circle cx="-3.5" cy="-2" r="1.8" fill="${K}"/><circle cx="3.5" cy="-2" r="1.8" fill="${K}"/><path d="M-4 5 Q0 1 4 5" stroke="${K}" stroke-width="2" fill="none"/>`);
const shine = (x, y, k = 1) => at(x, y, k, '<path d="M0 -12 Q2 -2 12 0 Q2 2 0 12 Q-2 2 -12 0 Q-2 -2 0 -12Z" fill="#fff" stroke="#ffc928" stroke-width="2"/>');
const salve = o => op(o, `<path d="M-22 -6 q4 -16 18 -12 q16 -6 22 6 q12 10 0 18 q-8 14 -22 8 q-18 4 -18 -20Z" fill="#fff" stroke="#8fd8c4" stroke-width="4"/><path d="M-12 0 q10 -12 22 0" fill="none" stroke="#8fd8c4" stroke-width="4" stroke-linecap="round"/>`);
const plaster = (t, k = .5) => t <= 0 ? '' : at(0, 0, k * Math.min(1, t * 1.15), `<g transform="translate(-50 -50)" stroke="${K}" stroke-width="5" stroke-linejoin="round">${ICON.band}</g>`);
const pain = o => op(o, '<path class="ache" d="M-40 -20 l-12 -7 M-44 0 h-13 M40 -20 l12 -7 M44 0 h13 M0 -36 v-12" stroke="#ff4d5e" stroke-width="5" stroke-linecap="round"/>');
const heartTag = (x, y, k = .24) => at(x, y, k, `<path d="${HEART}" fill="#ff5d73" stroke="${K}" stroke-width="12"/>`);
function strips(t, N = 5) {
  let s = ''; const n = t * N;
  for (let i = 0; i < N; i++) { const k = Math.max(0, Math.min(1, n - i)); if (k) s += `<rect x="${i % 2 ? -35 : 35 - 70 * k}" y="${-30 + i * 12}" width="${70 * k}" height="15" rx="5" fill="#fffdf6" stroke="${K}" stroke-width="4" transform="rotate(${i % 2 ? 4 : -4})"/>`; }
  return s + (t >= 1 ? heartTag(6, 2) : '');
}
const jaws = inner => `<g stroke="${K}" stroke-width="5" stroke-linejoin="round"><ellipse rx="37" ry="27" fill="#7a1f33"/><path d="M-20 20 Q0 2 20 20 Q0 32 -20 20Z" fill="#ff8a9a" stroke="none"/></g>${inner}<ellipse rx="37" ry="27" fill="none" stroke="${K}" stroke-width="5"/>`;

const ILL = {
  panda: { part: 'الأسنان', at: [178, 219, 54, 0], st: 'سنّه يؤلمه كثيرًا، ويحتاج إلى بيت دافئ.', say: 'آخ! سنّي يؤلمني.', done: 'صار السن أبيض ولامعًا!',
    steps: [['brush', 'تفريش', 'نظّف الأسنان بالفرشاة.', 9, 'الفرشاة تدغدغني!'], ['pick', 'السوسة', 'أزل السوسة من السن بهدوء.', 9, 'آه… أنا شجاع.'], ['fill', 'حشوة', 'ضع الحشوة البيضاء.', 8, 'لم يعد يؤلمني!']],
    draw: (a, b, c) => pain(1 - b) + jaws([-24, -8, 8, 24].map((x, i) => `<rect x="${x - 8}" y="${-24 + Math.abs(x) * .28}" width="16" height="${i === 2 ? 22 : 17}" rx="5" fill="#fff" stroke="${K}" stroke-width="3"/>`).join('') + op(1 - a, '<path d="M-31 -10 h14 M-15 -12 h14 M1 -10 h14 M17 -10 h14" stroke="#e8b92e" stroke-width="7" stroke-linecap="round"/><circle cx="-16" cy="-4" r="4" fill="#5cb85c"/><circle cx="22" cy="-3" r="4" fill="#c97b3b"/>')
      + `<ellipse cx="8" cy="-10" rx="${5.5 * (1 - b * .55)}" ry="${6.5 * (1 - b * .55)}" fill="#3a2417" opacity="${1 - c}"/>` + (b < 1 ? germ(8, 5 + b * 4, .62 * (1 - b)) : '') + (c > 0 ? op(c, shine(8, -11, .8) + shine(-22, -10, .45)) : '')) },
  penguin: { part: 'اليد', at: [297, 298, 44, -17], st: 'يدها مجروحة وتؤلمها، وتحتاج إلى بيت دافئ.', say: 'يدي مجروحة وتؤلمني.', done: 'اليد نظيفة وملفوفة!',
    steps: [['cotton', 'تنظيف', 'امسح الأوساخ عن الجرح بالقطنة.', 10, 'آه… برفق من فضلك.'], ['cream', 'مرهم', 'ادهن المرهم على الجرح.', 8, 'المرهم بارد ومريح!'], ['gauze', 'لفّ', 'لفّ الشاش حول اليد لفة بعد لفة.', 11, 'أشعر بتحسن…']],
    draw: (a, b, c) => (c < 1 ? op(1 - b * .7, red(.75) + '<path d="M-15 -10 L5 -15 M-17 2 L14 -4 M-9 14 L13 9" stroke="#d92f45" stroke-width="6" stroke-linecap="round"/>') + salve(b) + op(1 - a, `<g fill="#8a5a36" stroke="#5e3a20" stroke-width="7"><path transform="translate(-13 8) scale(.42)" d="${BLOB}"/><path transform="translate(14 -9) scale(.36) rotate(80)" d="${BLOB}"/></g>`) : '') + strips(c) },
  cow: { part: 'الرجل', at: [262, 366, 54, 0], st: 'رجلها مكسورة ولا تستطيع المشي، وتحتاج إلى بيت دافئ.', say: 'رجلي مكسورة…', done: 'الجبيرة جاهزة والرجل بأمان!',
    steps: [['ice', 'ثلج', 'ضع الثلج لتخفيف الورم.', 8, 'بارد! لكنه مريح.'], ['splint', 'تثبيت', 'ثبّت العظم بالجبيرة الخشبية.', 9, 'أمسك بي من فضلك.'], ['cast', 'جبس', 'غطِّ الرجل بالجبس الأبيض.', 11, 'جبيرتي جميلة!']],
    draw: (a, b, c) => pain(1 - b) + op(1 - a, red(.8, 36, 34)) + (c < 1 ? op(1 - c, `<path d="M-6 -30 L8 -12 L-9 0 L9 14 L-4 32" fill="none" stroke="#d92f45" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>`) : '')
      + (b > 0 ? `<g stroke="${K}" stroke-width="4" fill="#d9a05b"><rect x="${lerp(-74, -40, b)}" y="-44" width="14" height="88" rx="5"/><rect x="${lerp(60, 26, b)}" y="-44" width="14" height="88" rx="5"/></g>` : '')
      + (c > 0 ? `<rect x="-39" y="${46 - 92 * c}" width="78" height="${92 * c}" rx="13" fill="#fff" stroke="${K}" stroke-width="5"/>` : '') + (c >= 1 ? '<path d="M-39 -22 h78 M-39 24 h78" stroke="#cfd8df" stroke-width="4"/>' + heartTag(-10, -4, .3) + at(17, 6, .32, FXS) : '') },
  chick: { part: 'الرأس', at: [226, 96, 56, 12], st: 'وقع على رأسه وظهر له ورم، ويحتاج إلى بيت دافئ.', say: 'وقعت على رأسي!', done: 'زال الورم عن الرأس!',
    steps: [['ice', 'ثلج', 'ضع كيس الثلج على الورم حتى يصغر.', 10, 'برررد! لكنه مفيد.'], ['cream', 'مرهم', 'ادهن المرهم على مكان الضربة.', 7, 'رائحته طيبة!'], ['band', 'لاصق', 'ضع اللاصق على الرأس.', 6, 'صرت بطلًا!']],
    draw: (a, b, c) => pain(1 - a) + at(0, 0, 1 - a * .65, `<path d="M-32 16 C-32 -44 32 -44 32 16Z" fill="#ffb14d" stroke="${K}" stroke-width="5"/><ellipse cy="-12" rx="15" ry="11" fill="#ff5d5d" opacity=".8"/>`) + op(1 - a, at(-46, -34, .3, FXS) + at(44, -38, .24, FXS)) + (c < 1 ? salve(b) : '') + plaster(c, .72) },
  rabbit: { part: 'الأذن', at: [66, -8, 25, -5], st: 'أذنه ملتهبة ولا يسمع جيدًا، ويحتاج إلى بيت دافئ.', say: 'أذني تؤلمني، ارفع صوتك!', done: 'صار السمع ممتازًا!',
    steps: [['cotton', 'تنظيف', 'نظّف الأذن بالقطنة برفق.', 9, 'هذا يدغدغ!'], ['drops', 'قطرة', 'ضع قطرات الدواء في الأذن.', 8, 'أشعر بها تبرد.'], ['band', 'لاصق', 'ضع اللاصق على الأذن.', 6, 'أسمعك الآن بوضوح!']],
    draw: (a, b, c) => pain(1 - b) + op(1 - b, red(.85, 21, 44) + '<path d="M-9 -26 l18 8 -18 9 18 8 -18 9" fill="none" stroke="#d92f45" stroke-width="4"/>') + op(1 - a, `<g fill="#c9983d" stroke="#8a6420" stroke-width="3"><circle cx="-5" cy="16" r="8"/><circle cx="8" cy="0" r="6"/><circle cx="-3" cy="-18" r="7"/></g>`) + op(c < 1 ? b * .9 : 0, '<ellipse rx="15" ry="32" fill="#9fdcff" opacity=".6"/>') + plaster(c, .66) },
  cat: { part: 'العين', at: [152, 100, 42, 0], st: 'عينها حمراء وملتهبة، وتحتاج إلى بيت دافئ.', say: 'عيني تحرقني ولا أرى بها.', done: 'العين مرتاحة تحت الرقعة!',
    steps: [['cotton', 'مسح', 'امسح العين بقطنة مبللة.', 9, 'الماء دافئ ولطيف.'], ['drops', 'قطرة', 'ضع القطرة في العين حتى يزول الاحمرار.', 9, 'لا أرمش… لا أرمش!'], ['patch', 'رقعة', 'غطِّ العين بالرقعة لترتاح.', 6, 'صرت مثل القراصنة!']],
    draw: (a, b, c) => (c < 1 ? op(1 - b, red(.55, 34, 32) + '<path d="M-30 -14 q10 2 14 10 M30 -14 q-10 2 -14 10 M-30 14 q8 -2 13 -8 M30 14 q-8 -2 -13 -8" fill="none" stroke="#d92f45" stroke-width="3.5"/><path d="M-6 30 q-10 16 0 20 q10 -4 0 -20Z" fill="#7cd0ff" stroke="#120c10" stroke-width="3"/>') + op(1 - a, '<g fill="#e0c765" stroke="#a78c2c" stroke-width="3"><circle cx="-22" cy="17" r="7"/><circle cx="-8" cy="25" r="6"/><circle cx="21" cy="19" r="7"/></g>') : '')
      + op(c, `<path d="M-150 -58 L-20 -22 M20 -24 L68 -52" stroke="${K}" stroke-width="7" fill="none"/><path d="M-34 -24 Q0 -36 34 -24 Q36 28 0 34 Q-36 28 -34 -24Z" fill="#3a3f63" stroke="${K}" stroke-width="5"/>` + heartTag(0, 0, .36)) },
  fox: { part: 'اللسعة', at: [74, 62, 46, -20], st: 'لسعته نحلة في رأسه، ويحتاج إلى بيت دافئ.', say: 'لسعتني نحلة!', done: 'خرجت الشوكة وزال الألم!',
    steps: [['tweeze', 'ملقط', 'اسحب إبرة النحلة بالملقط ببطء.', 9, 'واحد، اثنان، ثلاثة…'], ['cream', 'مرهم', 'ادهن المرهم على اللسعة.', 8, 'خفّت الحكة.'], ['band', 'لاصق', 'ضع اللاصق على اللسعة.', 6, 'لن أسرق العسل ثانية!']],
    draw: (a, b, c) => (c < 1 ? op(1 - b * .8, `<ellipse rx="27" ry="24" fill="#ff5d5d" stroke="#c22c40" stroke-width="4"/><circle r="9" fill="#ffd0c4"/>`) : '') + pain(1 - a) + (a < 1 ? at(0, -a * 46, 1, `<path d="M-5 -30 L0 6 L5 -30Z" fill="${K}"/><ellipse cy="-36" rx="10" ry="12" fill="#ffd43b" stroke="${K}" stroke-width="4"/><path d="M-9 -36 h18" stroke="${K}" stroke-width="5"/>`) : '') + (c < 1 ? salve(b) : '') + plaster(c, .7) },
  frog: { part: 'البطن', at: [110, 204, 56, 0], st: 'بطنه يؤلمه لأنه أكل كثيرًا، ويحتاج إلى بيت دافئ.', say: 'بطني يقرقر ويؤلمني.', done: 'البطن مرتاح ودافئ!',
    steps: [['steth', 'فحص', 'استمع إلى البطن بالسماعة.', 7, 'هل تسمع القرقرة؟'], ['oil', 'تدليك', 'دلّك البطن بالزيت الدافئ حتى تهرب الجراثيم.', 10, 'هاهاها! هذا يدغدغ.'], ['bottle', 'قربة', 'ضع قربة الماء الدافئ على البطن.', 7, 'دافئ ومريح…']],
    draw: (a, b, c) => pain(1 - b) + op(1 - b, `<path d="M0 0 q8 -8 13 2 q3 14 -13 16 q-22 -2 -20 -22 q6 -22 28 -18 q24 8 18 32" fill="none" stroke="#7a8f2a" stroke-width="6" stroke-linecap="round"/>`) + (b < 1 ? op(.35 + a * .65, germ(-18, -20, 1 - b) + germ(20, 14, 1 - b) + germ(-16, 24, .8 * (1 - b))) : '') + op(c < 1 ? b * .5 : 0, '<ellipse rx="30" ry="34" fill="#ffe08a"/>')
      + op(c, at(0, 0, 1, `<rect x="-29" y="-24" width="58" height="56" rx="16" fill="#ff7d8b" stroke="${K}" stroke-width="5"/><rect x="-9" y="-37" width="18" height="15" rx="4" fill="#fff" stroke="${K}" stroke-width="4"/>` + at(0, 5, .4, `<path d="${HEART}" fill="#fff"/>`))) },
  koala: { part: 'الحبوب', at: [110, 116, 116, 0], st: 'ظهرت حبوب حمراء على وجهه، ويحتاج إلى بيت دافئ.', say: 'وجهي يحكّني كثيرًا!', done: 'اختفت كل الحبوب!',
    steps: [['cloth', 'تبريد', 'بلّل الوجه بقطعة قماش باردة.', 9, 'آه، ما أبردها!'], ['cream', 'مرهم', 'ادهن المرهم على كل حبة.', 11, 'خفّت الحكة.'], ['powder', 'بودرة', 'رشّ البودرة حتى تختفي الحبوب.', 9, 'آآتشو! شكرًا.']],
    draw: (a, b, c) => [[-34, 14], [-24, 24], [36, 10], [26, 26], [-15, -34], [16, -32], [1, -40], [-38, -4], [39, -8], [-8, 32]].map(([x, y], i) => { const m = Math.max(0, Math.min(1, b * 10 - i)), z = 1 - Math.max(0, Math.min(1, c * 10 - i)); return z > 0 ? at(x, y, z, `<circle r="${lerp(5.5, 4, a)}" fill="${a > .6 ? '#ff8f8f' : '#ff4d5e'}" stroke="#c22c40" stroke-width="1.2"/>` + op(m, '<circle r="5" fill="#fff" stroke="#8fd8c4" stroke-width="1.5"/>')) : ''; }).join('') + op(1 - a, '<path class="ache" d="M-46 6 q-4 4 0 8 M46 2 q4 4 0 8 M-10 -46 q4 -4 8 0" fill="none" stroke="#ff4d5e" stroke-width="2.5"/>') + (c >= 1 ? shine(-34, 14, .5) + shine(34, 8, .5) : '') },
  lion: { part: 'الشوكة', at: [70, 236, 42, 0], st: 'دخلت شوكة في قدمه، ويحتاج إلى بيت دافئ.', say: 'هناك شوكة في قدمي!', done: 'خرجت الشوكة ولُفّت القدم!',
    steps: [['tweeze', 'ملقط', 'اسحب الشوكة بالملقط ببطء.', 10, 'الأسد لا يبكي… آي!'], ['cotton', 'تعقيم', 'نظّف مكان الشوكة بالقطنة.', 8, 'شكرًا يا صديقي.'], ['gauze', 'لفّ', 'لفّ الشاش حول القدم.', 10, 'سأزأر من جديد!']],
    draw: (a, b, c) => (c < 1 ? op(1 - b * .75, red(.85, 24, 16) + '<circle r="5" fill="#a81f33"/>') : '') + pain(1 - a) + (a < 1 ? at(a * 16, -a * 50, 1, `<path d="M-8 -44 Q12 -30 1 4 Q-12 -14 -8 -44Z" fill="#8a5a36" stroke="${K}" stroke-width="4"/>`, 16) : '') + (c > 0 ? at(0, 0, .92, strips(c, 4), 0) : '') },
  elephant: { part: 'الزكام', at: [146, 142, 50, 0], st: 'أصابه زكام وخرطومه مسدود، ويحتاج إلى بيت دافئ.', say: 'آآتشو! خرطومي مسدود.', done: 'صار التنفس سهلًا!',
    steps: [['tissue', 'منديل', 'امسح الخرطوم بالمنديل.', 8, 'فففوووو!'], ['drops', 'قطرة', 'ضع القطرة لفتح الخرطوم.', 8, 'بدأ ينفتح…'], ['steam', 'بخار', 'قرّب البخار الدافئ ليتنفس براحة.', 9, 'ما أجمل الرائحة!']],
    draw: (a, b, c) => op(1 - b, red(.6, 30, 24)) + op(1 - a, `<path d="M4 6 q-9 26 2 32 q12 -4 6 -32Z M20 4 q-6 18 3 22 q9 -4 4 -22Z" fill="#a9e06b" stroke="#5b8f2a" stroke-width="4"/>`) + op(1 - b, at(-34, -26, .62, germ(0, 0)) + at(40, -20, .5, germ(0, 0))) + op(c < 1 ? c : 0, '<path d="M-24 34 q-9 -12 0 -24 q9 -12 0 -24 M4 40 q-9 -12 0 -24 M32 34 q-9 -12 0 -24 q9 -12 0 -24" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>') + (c >= 1 ? shine(26, -18, 1) + shine(-26, 16, .7) : '') },
  dino: { part: 'الحلق', at: [110, 138, 58, 0], st: 'حلقه ملتهب ولا يستطيع الزئير، ويحتاج إلى بيت دافئ.', say: 'حلقي… صوتي اختفى.', done: 'عاد الصوت: رااار!',
    steps: [['glass', 'غرغرة', 'ساعده على الغرغرة بالماء والملح.', 8, 'غررررغررر!'], ['spray', 'بخاخ', 'رشّ الدواء في الحلق.', 8, 'طعمه مثل النعناع.'], ['honey', 'عسل', 'أعطه العسل الدافئ ليهدأ الحلق.', 8, 'لذيذ جدًا!']],
    draw: (a, b, c) => pain(1 - b) + jaws(op(1 - b, '<ellipse cy="-4" rx="19" ry="14" fill="#ff3b4e"/>') + `<path d="M-5 -26 Q-6 -8 0 -4 Q6 -8 5 -26Z" fill="${b < .7 ? '#ff5d6e' : '#ffa3ae'}" stroke="${K}" stroke-width="3"/><path d="M-27 -17 l5 12 7 -17Z M27 -17 l-5 12 -7 -17Z" fill="#fff" stroke="${K}" stroke-width="3"/>` + (a < 1 ? germ(-17, 6, .6 * (1 - a)) + germ(17, 5, .6 * (1 - a)) : '') + op(c * .8, '<path d="M-20 18 Q0 4 20 18 Q0 28 -20 18Z" fill="#ffc22e"/>') + (c >= 1 ? shine(20, 8, .6) : '')) },
};
// الفم مغلق في البيت، ولا يُفتح إلا في مشهد العلاج: يظهر مكانه احمرار الألم فقط
ILL.panda.shut = ILL.dino.shut = () => pain(1) + `<g transform="translate(30 4)">${red(.5, 15, 11)}</g>`;
// ----- جروح الجسم: أربعة لكل حيوان، ولكل جرح ثلاث خطوات -----
const dirt = o => op(o, `<g fill="#8a5a36" stroke="#5e3a20" stroke-width="7"><path transform="translate(-14 9) scale(.4)" d="${BLOB}"/><path transform="translate(15 -10) scale(.34) rotate(80)" d="${BLOB}"/></g>`);
const slash = (o, d) => op(o, red(.6) + `<path d="${d}" fill="none" stroke="#d92f45" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>`);
const CUTS = [
  { part: 'خدش الجبين', say: 'هنا خدش يؤلمني.', done: 'صار الجبين نظيفًا!',
    steps: [['cotton', 'تنظيف', 'امسح الأوساخ عن الخدش.', 4.5, 'آه… برفق.'], ['cream', 'مرهم', 'ادهن المرهم على الخدش.', 4.5, 'بارد ومريح!'], ['band', 'لاصق', 'ضع اللاصق على الخدش.', 4, 'ما أجمله!']],
    draw: (a, b, c) => (c < 1 ? slash(1 - b * .7, 'M-17 -12 L6 -16 M-18 1 L15 -4 M-9 14 L14 9') + salve(b) + dirt(1 - a) : '') + plaster(c, .72) },
  { part: 'جرح البطن', say: 'بطني مجروح هنا.', done: 'جرح البطن ملفوف!',
    steps: [['cloth', 'غسل', 'اغسل الجرح بقطعة قماش مبللة.', 4.5, 'الماء دافئ.'], ['spray', 'تعقيم', 'رشّ المعقّم على الجرح.', 4.5, 'يلسع قليلًا!'], ['gauze', 'لفّ', 'لفّ الشاش على الجرح.', 5, 'أشعر بتحسن.']],
    draw: (a, b, c) => (c < 1 ? slash(1 - b * .6, 'M-22 8 L-11 -9 L0 7 L11 -9 L22 6') + op(b * .8, '<path d="M-20 -10 q8 -10 16 -2 q10 -10 18 2 q12 6 4 16 q-10 10 -20 4 q-14 6 -20 -4Z" fill="#cdf1ff" stroke="#7cc3e8" stroke-width="3"/>') + dirt(1 - a) : '') + (c > 0 ? strips(c, 4) : '') },
  { part: 'كدمة الذراع', say: 'ذراعي متورمة.', done: 'زال ورم الذراع!',
    steps: [['ice', 'ثلج', 'ضع الثلج على الكدمة.', 4.5, 'برررد!'], ['cream', 'مرهم', 'ادهن المرهم على الكدمة.', 4.5, 'خفّ الألم.'], ['band', 'لاصق', 'ضع اللاصق على الكدمة.', 4, 'شكرًا لك!']],
    draw: (a, b, c) => (c < 1 ? at(0, 0, 1 - a * .3, `<ellipse rx="26" ry="23" fill="#a65bd0" opacity=".75"/><ellipse cx="-3" cy="-2" rx="15" ry="13" fill="#ff6f8f" opacity=".9"/>`) + op(1 - a, at(34, -26, .22, FXS)) + salve(b) : '') + plaster(c, .72) },
  { part: 'جرح القدم', say: 'دخلت شوكة صغيرة هنا.', done: 'خرجت الشوكة من القدم!',
    steps: [['tweeze', 'ملقط', 'اسحب الشوكة الصغيرة بالملقط.', 4.5, 'آي!'], ['cotton', 'تنظيف', 'نظّف مكان الشوكة بالقطنة.', 4.5, 'هذا أفضل.'], ['band', 'لاصق', 'ضع اللاصق على القدم.', 4, 'سأمشي من جديد!']],
    draw: (a, b, c) => (c < 1 ? op(1 - b * .8, red(.85, 25, 19) + '<circle r="5" fill="#a81f33"/>') : '') + (a < 1 ? at(a * 14, -a * 44, .8, `<path d="M-8 -44 Q12 -30 1 4 Q-12 -14 -8 -44Z" fill="#8a5a36" stroke="${K}" stroke-width="5"/>`, 16) : '') + plaster(c, .72) },
];
for (const c of CAST) { const i = ILL[c.id]; c.ill = i; c.hand = i.at; if (c.vb) { const [x, y, , h] = c.vb, k = 440 / h, [a, b, w, r] = i.at; c.hand = [(a - x) * k, (b - y) * k, w * k, r]; } }
// مواضع الجروح: الجبين والبطن والذراع والقدم. ينتقل الجرح إلى الجهة الأخرى إذا وقع على مكان الألم الأساسي، ويُحذف إذا بقي فوقه
for (const c of CAST) {
  const [a, b] = c.eyes, d = Math.min(b[0] - a[0], 170), [mx, my] = c.mid || [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], [nx, , nw] = c.neck, h = c.hand;
  const hit = ([x, y]) => Math.hypot(x - h[0], y - h[1]) < h[2] * .62 + 34;
  c.cuts = [[mx + d * .34, my - d * .56, 42, 10], [nx - 2, 338, 44, 0], [nx - nw * .43, 318, 38, -14], [nx + nw * .36, 404, 38, 8]].map(p => !hit(p) ? p : hit([2 * nx - p[0], p[1]]) ? null : [2 * nx - p[0], p[1], p[2], -p[3]]);
  // مكان الألم عند هؤلاء كبير أو في الوسط، فمواضع جروحهم محددة يدويًا
  if (c.id === 'frog') c.cuts = [[nx, 100, 42, 10], null, [nx - 92, 344, 38, -14], [nx + 104, 408, 38, 8]];
  if (c.id === 'koala') c.cuts = [null, [nx, 356, 44, 0], [nx - 82, 338, 38, -14], [nx + 62, 404, 38, 8]];
  if (c.id === 'dino') c.cuts[1] = [nx, 356, 44, 0];
}
// ----- تنظيف الأسنان: لكل الحيوانات، عشر ثوانٍ في المجموع -----
const TEETH = { part: 'الأسنان', say: 'هيا ننظف أسناني!', done: 'الأسنان نظيفة ولامعة!',
  steps: [['paste', 'معجون', 'ضع المعجون على الأسنان.', 7, 'رائحته مثل النعناع!'], ['brush', 'تفريش', 'نظّف الأسنان بالفرشاة.', 18, 'الفرشاة تدغدغني!'], ['glass', 'مضمضة', 'اشطف الفم بالماء.', 10.7, 'غررررغررر!']],
  draw: (a, b, c) => jaws([-24, -8, 8, 24].map(x => `<rect x="${x - 8}" y="${-24 + Math.abs(x) * .28}" width="16" height="17" rx="5" fill="#fff" stroke="${K}" stroke-width="3"/>`).join('') + [-15, 0, 15].map(x => `<rect x="${x - 7.5}" y="${11 - Math.abs(x) * .2}" width="15" height="12" rx="4" fill="#fff" stroke="${K}" stroke-width="3"/>`).join('')
    + op(1 - b, '<path d="M-30 -10 h12 M-14 -11 h12 M2 -11 h12 M18 -10 h12 M-20 16 h10 M-5 19 h10 M10 16 h10" stroke="#e8b92e" stroke-width="6" stroke-linecap="round"/><circle cx="-14" cy="-6" r="4" fill="#5cb85c"/><circle cx="20" cy="-5" r="3.5" fill="#c97b3b"/>') + (b < 1 ? germ(-22, 3, .5 * (1 - b)) + germ(9, 3, .55 * (1 - b)) : '')
    + op(a * (1 - b), [-24, -8, 8, 24].map(x => `<path d="M${x - 6} -13 q3 -6 6 0 q3 6 6 0" fill="none" stroke="#4bc6a8" stroke-width="6" stroke-linecap="round"/>`).join('')) + op(b * (1 - c), '<g fill="#fff" stroke="#8fd3ee" stroke-width="2.5"><circle cx="-24" cy="-3" r="8"/><circle cx="-10" cy="4" r="10"/><circle cx="8" cy="-2" r="9"/><circle cx="22" cy="5" r="8"/><circle cx="0" cy="14" r="8"/><circle cx="-18" cy="13" r="6"/></g>')
    + (c > .3 ? op(c, shine(-20, -12, .7) + shine(12, -10, .85) + shine(2, 14, .5)) : '')) };
for (const c of CAST) { const [a, b] = c.eyes, d = Math.min(b[0] - a[0], 170), [x, y] = c.mid || [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; c.mouth = c.ill.shut ? c.hand : [x, y + d * .5, Math.max(46, d * .42), 0]; }
const cutsLeft = (c, st) => c.cuts.map((q, i) => i).filter(i => c.cuts[i] && st.cuts[i][2] < 1);
const hurtOf = (c, st) => st.wound || cutsLeft(c, st).length > 0;
// i = -1 مكان الألم الأساسي، ٠ فأكثر جروح الجسم. open يفتح الفم
function sore(c, st, i) { return i === 't' ? { i, pos: c.mouth, ill: TEETH, v: st.teeth ||= [0, 0, 0] } : i < 0 ? { i, pos: c.hand, ill: c.ill, v: st.cure } : { i, pos: c.cuts[i], ill: CUTS[i], v: st.cuts[i] }; }
function soreSvg(c, st, i, open) {
  const { pos: [x, y, w, r], ill, v } = sore(c, st, i), t = i < 0 && !st.wound ? [1, 1, 1] : v;
  return `<g data-s="${i}" transform="translate(${x} ${y}) rotate(${r}) scale(${w / 60})">${ill.shut && !open ? (st.wound ? ill.shut() : '') : ill.draw(...t)}</g>`;
}
const illSvg = (c, st, open, teeth) => c.cuts.map((q, i) => q ? soreSvg(c, st, i) : '').join('') + (teeth && c.ill.shut ? '' : soreSvg(c, st, -1, open)) + (teeth ? soreSvg(c, st, 't') : '');
