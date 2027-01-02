'use strict';
// بيانات اللعبة: الأسلحة والملحقات والعملاء والأطوار والحفظ
const WEAPONS = {
  saqr:  {n:'صقر-7',  t:'بندقية هجومية', dmg:27, rpm:680, mag:30, res:120, rel:2.1, hip:.034, ads:.0035, rec:.0105, rng:40, adsT:.22, mv:.95, auto:1, zoom:1.35},
  wamid: {n:'وميض-9', t:'رشاش قصير',     dmg:21, rpm:900, mag:32, res:160, rel:1.7, hip:.026, ads:.007,  rec:.0085, rng:20, adsT:.16, mv:1.05,auto:1, zoom:1.25},
  sayl:  {n:'سيل-60', t:'رشاش خفيف',     dmg:26, rpm:610, mag:75, res:225, rel:4.0, hip:.05,  ads:.005,  rec:.0095, rng:46, adsT:.36, mv:.84, auto:1, zoom:1.35},
  nab:   {n:'ناب-4',  t:'بندقية قنص خفيفة',dmg:52,rpm:290, mag:14, res:70,  rel:2.2, hip:.045, ads:.0015, rec:.022,  rng:70, adsT:.26, mv:.93, auto:0, zoom:1.6},
  mada:  {n:'مدى-50', t:'قناصة',          dmg:120,rpm:48,  mag:6,  res:30,  rel:3.0, hip:.09,  ads:.0002, rec:.05,   rng:200,adsT:.36, mv:.88, auto:0, zoom:4.5, scope:1},
  raad:  {n:'رعد-12', t:'بندقية خرطوش',   dmg:17, rpm:78,  mag:7,  res:35,  rel:2.8, hip:.06,  ads:.045,  rec:.045,  rng:9,  adsT:.2,  mv:1.0, auto:0, zoom:1.15, pel:8},
  zair:  {n:'زئير-39',t:'بندقية ثقيلة',   dmg:37, rpm:520, mag:25, res:100, rel:2.5, hip:.042, ads:.005,  rec:.016,  rng:48, adsT:.28, mv:.91, auto:1, zoom:1.35},
  hubub: {n:'هبوب-3', t:'بندقية رشقات',   dmg:33, rpm:880, mag:30, res:120, rel:2.2, hip:.036, ads:.0025, rec:.008,  rng:55, adsT:.23, mv:.95, auto:0, burst:3, zoom:1.4},
  nahl:  {n:'نحل-20', t:'رشاش خاطف',      dmg:17, rpm:1080,mag:44, res:176, rel:1.9, hip:.024, ads:.009,  rec:.0065, rng:15, adsT:.14, mv:1.08,auto:1, zoom:1.2},
  qaws:  {n:'قوس-1',  t:'قوس صامت',       dmg:105,rpm:70,  mag:1,  res:24,  rel:1.25,hip:.03,  ads:.0008, rec:.012,  rng:60, adsT:.24, mv:1.02,auto:0, zoom:1.7, sil:1},
  isar:  {n:'إعصار',  t:'مسدس رشاش',      dmg:18, rpm:950, mag:20, res:100, rel:1.5, hip:.04,  ads:.011,  rec:.014,  rng:12, adsT:.12, mv:1.08,auto:1, zoom:1.15},
  mitraqa:{n:'مطرقة', t:'مسدس دوّار',      dmg:62, rpm:150, mag:6,  res:36,  rel:2.3, hip:.035, ads:.003,  rec:.042,  rng:26, adsT:.17, mv:1.06,auto:0, zoom:1.25},
  shazya:{n:'شظية',   t:'مسدس',           dmg:32, rpm:360, mag:12, res:60,  rel:1.4, hip:.03,  ads:.006,  rec:.018,  rng:18, adsT:.12, mv:1.1, auto:0, zoom:1.15}
};
const PRIMARY = ['saqr','zair','hubub','wamid','nahl','sayl','nab','mada','qaws','raad'];
const SECONDARY = ['shazya','isar','mitraqa'];
const ATTACH = {
  sight: {n:'المنظار', o:{
    none:{n:'منظار حديدي', d:'بلا تغيير'},
    dot: {n:'نقطة حمراء', d:'رؤية أوضح وتصويب أدق', f:s=>{s.ads*=.85;s.zoom=Math.max(s.zoom,1.45);s.adsT*=1.05}},
    x3:  {n:'عدسة ×3',    d:'تقريب بعيد، تصويب أبطأ', f:s=>{s.zoom=Math.max(s.zoom,3);s.ads*=.7;s.adsT*=1.25;s.scope=1}}}},
  muzzle:{n:'الفوهة', o:{
    none:{n:'فوهة قياسية', d:'بلا تغيير'},
    sil: {n:'كاتم صوت',   d:'لا يكشفك على الرادار، مدى أقل', f:s=>{s.sil=1;s.rng*=.85}},
    comp:{n:'مثبّت ارتداد',d:'ارتداد أقل، تصويب أبطأ', f:s=>{s.rec*=.72;s.adsT*=1.1}}}},
  mag:   {n:'المخزن', o:{
    none:{n:'مخزن قياسي', d:'بلا تغيير'},
    ext: {n:'مخزن موسّع', d:'طلقات أكثر 40%، حركة أبطأ', f:s=>{s.mag=Math.round(s.mag*1.4);s.mv*=.97;s.rel*=1.12}},
    fast:{n:'تلقيم سريع', d:'تلقيم أسرع 30%، ذخيرة احتياطية أقل', f:s=>{s.rel*=.7;s.res=Math.round(s.res*.8)}}}},
  grip:  {n:'المقبض', o:{
    none:{n:'مقبض قياسي', d:'بلا تغيير'},
    lite:{n:'مقبض خفيف',  d:'تصويب وحركة أسرع، ارتداد أعلى', f:s=>{s.adsT*=.75;s.mv*=1.04;s.rec*=1.12}},
    firm:{n:'مقبض ثابت',  d:'دقة أعلى من الخصر، حركة أبطأ', f:s=>{s.hip*=.7;s.rec*=.88;s.mv*=.97}}}}
};
const CAMOS = [
  {n:'فولاذ', c:0x3b4448, k:0},{n:'رمال', c:0xb08d5b, k:10},{n:'مرجان', c:0xc4472b, k:25},
  {n:'بحر', c:0x1f6f78, k:50},{n:'نحاس', c:0xb8733a, k:90},{n:'لؤلؤ', c:0xe6e0d2, k:150}];
const OPERATORS = [
  {id:'rami', n:'مِرساة', b:'حارس المرفأ القديم', lv:1, cloth:0x4a5a52, vest:0x2a3230, gear:0x7a6a48, scarf:0xc4472b},
  {id:'raml', n:'سَموم',  b:'كشّافة الصحراء',     lv:3, cloth:0xa88c62, vest:0x6b5436, gear:0x3e3325, scarf:0xe8dcc0},
  {id:'mawj', n:'لُجّة',   b:'غوّاص الليل',        lv:6, cloth:0x1d3f49, vest:0x10242b, gear:0x2c6b73, scarf:0x7fc4bd},
  {id:'jamr', n:'جَمرة',  b:'خبير المتفجرات',     lv:10,cloth:0x3a2a2a, vest:0x7a2d1c, gear:0x1c1616, scarf:0xe07a3a}];
const SKILLS = {
  pulse:{n:'نبضة كشف', d:'تكشف الأعداء عبر الجدران 6 ثوانٍ', cd:40},
  shield:{n:'درع طاقة', d:'يمتص 100 نقطة ضرر', cd:45},
  heal:{n:'إنعاش سريع', d:'يعيد صحتك كاملة ويزيد سرعتك', cd:30}};
const STREAKS = [
  {id:'radar', n:'رادار', k:3},{id:'strike', n:'غارة', k:5},{id:'drone', n:'مسيّرة', k:8}];
const MODES = {
  camp:{n:'الحملة', d:'', time:9999, maps:['harbor']},
  tdm:{n:'اشتباك الفرق', d:'5 ضد 5، أول فريق يبلغ 50 إقصاءً يفوز', goal:50, time:480, maps:['harbor','souk','station']},
  dom:{n:'السيطرة', d:'احتلوا النقاط الثلاث واجمعوا 120 نقطة', goal:120, time:480, maps:['harbor','souk','station']},
  ffa:{n:'كل لنفسه', d:'8 مقاتلين، أول من يبلغ 20 إقصاءً', goal:20, time:480, maps:['souk','harbor','station']},
  br: {n:'الناجي الأخير', d:'اهبط على الجزيرة، اجمع العتاد، وانجُ من 24 خصمًا', time:9999, maps:['island']},
  siege:{n:'الحصار', d:'موجات لا تنتهي من الآلات ليلًا، وترقية بعد كل موجة', time:9999, maps:['harborN','soukN','stationN']}};
const MAPS = {harbor:'المرفأ',souk:'السوق القديم',island:'جزيرة الرماد',harborN:'المرفأ ليلًا',soukN:'السوق ليلًا',station:'محطة القطار',stationN:'المحطة ليلًا'};
const RANKS = [[0,'مجنّد'],[1500,'كشّاف'],[4000,'مقاتل'],[8000,'محترف'],[15000,'نخبة'],[26000,'سيّد المرفأ']];
const DIFF = [{n:'سهل',react:.8,err:.08,dmg:.38},{n:'متوسط',react:.5,err:.055,dmg:.55},{n:'صعب',react:.25,err:.034,dmg:.8}];
const MISSIONS = [
  {id:'kills',n:'أقصِ 20 خصمًا',g:20},{id:'heads',n:'حقق 6 إصابات رأس قاتلة',g:6},{id:'wins',n:'افز بمباراتين',g:2},
  {id:'caps',n:'احتل 4 نقاط سيطرة',g:4},{id:'nades',n:'أقصِ 3 خصوم بالقنابل',g:3},{id:'waves',n:'اجتز 6 موجات حصار',g:6}];
const NAMES = ['ذئب','شاهين','نورس','عقرب','برق','طوفان','غسق','فهد','رماد','صدى','وشق','نيزك','سيف','قرش','ضباب','زوبعة','حجر','شهاب','ليل','نمر','موج','رمح','صاعق','غراب','ملح','نسر'];

const SAVE_KEY = 'harbor-shadows-v1';
const S = Object.assign({name:'القائد', xp:0, op:'rami', skill:'pulse', gun:'saqr', sec:'shazya', mode:'tdm', map:{}, diff:1, camp:{done:{}}, v:0,
  att:{}, camo:{}, gk:{}, st:{k:0,d:0,w:0,m:0}, day:'', prog:{}, done:{},
  set:{sens:1, adsSens:.7, vol:.7, q:1, auto:1, music:1, padInv:0, mb:matchMedia('(prefers-reduced-motion:reduce)').matches?0:1}},
  (()=>{try{return JSON.parse(localStorage.getItem(SAVE_KEY))||{}}catch(e){return {}}})());
{ // خيارات أضيفت لاحقًا: القيم الافتراضية تكمل الحفظ القديم
  const touch=matchMedia('(pointer:coarse)').matches,q=S.set.q;S.set=Object.assign({sh:q===0||touch&&q<2?1:2,rf:1,tod:0,rain:q?2:1,res:1,fps:touch?60:0,dyn:1,showF:0,fov:72,tAds:1,tCr:1,tRun:0,adsTog:0,crTog:1,runTog:0,invY:0,stickFix:0,btnOp:1,mb:matchMedia('(prefers-reduced-motion:reduce)').matches?0:1},S.set);
  for(const k of['keys','pad','touch'])if(!S[k])S[k]={};
}
if(S.v<2){S.v=2;S.set.auto=0} // الإطلاق التلقائي متوقف افتراضيًا
function save(){try{localStorage.setItem(SAVE_KEY,JSON.stringify(S))}catch(e){}}
const levelOf = xp => 1+Math.floor(Math.sqrt(xp/150));
const xpAt = lv => 150*(lv-1)**2;
const rankOf = xp => RANKS.filter(r=>xp>=r[0]).pop()[1];
const attOf = id => Object.assign({sight:'none',muzzle:'none',mag:'none',grip:'none'}, S.att[id]);
function gunStats(id, att){
  const s = Object.assign({id}, WEAPONS[id]);
  for(const k in ATTACH){const o=ATTACH[k].o[att&&att[k]||'none']; if(o&&o.f&&!(id==='mada'&&k==='sight')) o.f(s)}
  return s;
}
function dailyMissions(){
  const d=new Date(), key=d.getFullYear()+'-'+d.getMonth()+'-'+d.getDate();
  if(S.day!==key){S.day=key;S.prog={};S.done={};save()}
  const i=d.getDate()+d.getMonth(); return [0,1,2].map(j=>MISSIONS[(i+j*2+(j===2?1:0))%6]);
}
function mission(id,n=1){S.prog[id]=(S.prog[id]||0)+n}
const rnd=(a=1,b)=>b===undefined?Math.random()*a:a+Math.random()*(b-a);
const pick=a=>a[Math.floor(Math.random()*a.length)];
const clamp=(v,a,b)=>v<a?a:v>b?b:v;
const lerp=(a,b,t)=>a+(b-a)*t;
const angDiff=(a,b)=>{let d=(a-b)%(Math.PI*2); if(d>Math.PI)d-=Math.PI*2; if(d<-Math.PI)d+=Math.PI*2; return d};
