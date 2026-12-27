'use strict';
// الحملة: ثماني مراحل متتابعة بأهداف ونقاط حفظ. الإحداثيات بالأمتار على خريطة كل مرحلة
// أنواع الخطوات: go بلوغ، clear تطهير، use عمل يدوي، hold تثبيت موقع، live صمود، wreck تدمير، tank صهريج، boss زعيم
const CAMP=[
  {id:'pier',n:'الرصيف السابع',place:'المرفأ الشرقي',time:'05:40 صباحًا',map:'harbor',gun:'saqr',sec:'shazya',att:{sight:'dot'},start:[-31,19],mates:2,par:210,
   brief:'رست سفينة «الفنار» بلا إذن، وحمولتها مخفية. ادخل الرصيف مع ياسر وسمر، وصوّر سجلّ الشحنات، ثم انسحب قبل وصول الإمداد.',
   steps:[
    {k:'go',p:[-21,12],r:4.5,t:'تقدّم بين الحاويات',say:[['نوف','كتيبة الفنار، الرصيف أمامكم. تقدّموا بهدوء.'],['ياسر','خلفك مباشرة.']],hint:'move'},
    {k:'clear',p:[-3,13],foes:[[-7,13,2],[2,13,2]],t:'طهّر الممر الجنوبي',say:[['سمر','حرّاس عند الحاويات! استتروا.']],hint:'stance'},
    {k:'use',p:[2.6,1.8],foes:[[5,0,2],[-3,-2,2]],t:'صوّر سجلّ الشحنات في المستودع',act:'صوّر السجل',dur:3.5,prop:'desk',say:[['نوف','السجل في المستودع الأوسط.']]},
    {k:'live',p:[0,2],sec:38,wave:{n:3,every:9,max:6,from:[[22,-3],[8,-20],[-20,-18]]},t:'اصمد حتى يكتمل الإرسال',say:[['نوف','الصور تصل. أبقوهم بعيدًا أربعين ثانية.'],['ياسر','إنهم قادمون من الشمال!']]},
    {k:'clear',p:[24,-14],foes:[[22,-14,3],[29,-3,2]],t:'افتح الطريق إلى الزورق',say:[['نوف','وصلت. السجل يذكر آلات قتال، لا بضائع. انسحبوا.']]},
    {k:'go',p:[31,-20],r:4,limit:60,t:'اركض إلى الزورق',say:[['سمر','إمدادهم على بُعد دقيقة. اركضوا!']]}]},
  {id:'alley',n:'زقاق العطّارين',place:'السوق القديم',time:'02:15 ظهرًا، عاصفة رملية',map:'souk@dust',gun:'wamid',sec:'mitraqa',att:{mag:'ext'},start:[-27,23],mates:2,par:220,
   brief:'كاتب الشحنات اختبأ في السوق، ومعه قرص يكشف من اشترى الآلات. رجال «القوس الأسود» يفتّشون البيوت بيتًا بيتًا. اسبقهم.',
   steps:[
    {k:'go',p:[-19,14],r:4,t:'ادخل السوق من الزقاق الغربي',say:[['نوف','العاصفة تحجب رؤيتهم، ورؤيتكم أيضًا.']]},
    {k:'clear',p:[-17,8],foes:[[-17,8,2],[-10,6,2]],t:'طهّر البيت الأول',say:[['ياسر','أصوات في الداخل. ادخل أنت أولًا.']]},
    {k:'use',p:[-17,8],t:'فتّش البيت عن أثر الكاتب',act:'فتّش الطاولة',dur:3,prop:'desk',say:[['سمر','البيت خالٍ. ابحث عن رسالة.']]},
    {k:'clear',p:[6,3],foes:[[5,6,3],[9,-3,2]],t:'اعبر ساحة النافورة',say:[['نوف','الرسالة تشير إلى البيت الشمالي. اعبروا الساحة.']]},
    {k:'use',p:[-1.6,-18.5],foes:[[-2,-14,2],[6,-9,2]],t:'خذ القرص من البيت الشمالي',act:'خذ القرص',dur:3,prop:'desk',say:[['ياسر','بقي زقاق واحد.']]},
    {k:'live',p:[-2,-18.5],sec:42,wave:{n:2,every:8,max:5,from:[[14,-14],[-10,-13],[4,2]]},t:'اصمد في البيت حتى يُفتح الطريق',say:[['نوف','رصدوكم. تحصّنوا بالنوافذ.'],['سمر','انبطح تحت النافذة إن اشتدّ الرمي.']]},
    {k:'go',p:[27,-23],r:4,limit:55,foes:[[20,-13,2]],t:'اخرج من البوابة الشرقية',say:[['نوف','السيارة عند البوابة. الآن.']]}]},
  {id:'train',n:'قطار العاشرة',place:'محطة الجنوب',time:'06:50 مساءً',map:'station@dusk',gun:'zair',sec:'isar',att:{sight:'dot',grip:'firm'},start:[-34,0],mates:2,par:240,
   brief:'القرص يذكر قطار وقود يغادر الليلة إلى مصنع الآلات. عطّل مولّدات الإشارة الثلاثة، ثم فجّر الصهريج، ولا تترك لهم وقودًا.',
   steps:[
    {k:'clear',p:[-22,8],foes:[[-20,8,3],[-24,-9,2]],t:'اقتحم طرف المحطة',say:[['نوف','المحطة أمامكم. حرّاس على الرصيفين.']]},
    {k:'wreck',at:[[-21,-13],[2,-11.4],[25,13]],foes:[[-12,-8,2],[2,-15,2]],wave:{n:2,every:14,max:5,from:[[30,0],[16,14],[14,-18]]},t:'دمّر مولّدات الإشارة',say:[['سمر','المولّدات صناديق حمراء. الرصاص يكفيها، والقنبلة أسرع.']],hint:'nade'},
    {k:'clear',p:[14,8],foes:[[12,8,3],[8,0,2]],t:'طهّر الرصيف الجنوبي',say:[['ياسر','انطفأت الإشارات. القطار عالق.']]},
    {k:'tank',p:[20.2,3],t:'أطلق النار على الصهريج حتى ينفجر',wave:{n:2,every:12,max:4,from:[[30,-14],[-4,-8]]},say:[['نوف','الصهريج الأبيض. ابتعدوا عنه قبل أن ينفجر.']]},
    {k:'go',p:[33,-19],r:4,limit:50,foes:[[24,-8,2]],t:'ابتعد عن النيران',say:[['سمر','السماء تشتعل! إلى الشمال الشرقي!']]}]},
  {id:'eyes',n:'عيون الليل',place:'المرفأ الشرقي',time:'01:30 ليلًا',map:'harborN',gun:'qaws',sec:'shazya',att:{},satt:{muzzle:'sil'},start:[-31,-21],mates:0,quiet:1,par:240,
   brief:'مهمة فردية بلا ضجيج. ازرع جهازي تنصّت في المرفأ ثم اختفِ. الحارس يراك من بعيد وأنت واقف، ومن قريب فقط وأنت منبطح.',
   steps:[
    {k:'go',p:[-19,-20],r:3.5,t:'تسلّل بمحاذاة الجدار الشمالي',foes:[[-9,-20,1],[-16,-9,1]],say:[['نوف','أنت وحدك. إن كشفوك جاء الإمداد.']],hint:'quiet'},
    {k:'use',p:[2,-14.6],foes:[[4,-14.6,1],[-2,-8.5,1]],t:'ازرع الجهاز الأول بين الحاويات',act:'ازرع الجهاز',dur:3,prop:'bug',say:[['نوف','القوس صامت، والسكين أيضًا.']]},
    {k:'go',p:[0,2.4],r:3,foes:[[4,1,1],[-6,1,1]],t:'اعبر المستودع',say:[['نوف','المستودع مظلم. الزم الأرض.']]},
    {k:'use',p:[21,15.5],foes:[[17,14,1],[26,9,1],[24,19,1]],t:'ازرع الجهاز الثاني قرب مكتبهم',act:'ازرع الجهاز',dur:3,prop:'bug',say:[['نوف','بقي جهاز واحد عند الركن الجنوبي الشرقي.']]},
    {k:'go',p:[31,20],r:3.5,limit:70,t:'اختفِ في الماء',say:[['نوف','أسمعهم الآن. ذكروا اسمًا: «الجبّار». اخرج.']]}]},
  {id:'ash',n:'أرض الرماد',place:'جزيرة الرماد',time:'07:20 صباحًا، ضباب',map:'island@mist',gun:'mada',sec:'zair',att:{},satt:{sight:'dot'},start:[-88,-30],mates:2,par:300,
   brief:'المصنع مخفيّ في الجزيرة، ومنصّتان تحرسان سماءها. أسقط المنصّتين، وخذ ساحة الحاويات، ثم أقصِ مهندس الآلات قبل أن يهرب.',
   steps:[
    {k:'go',p:[-72,-8],r:6,t:'اصعد من الشاطئ إلى القرية',say:[['نوف','المسافات طويلة هنا. القنّاصة أولًا.'],['ياسر','نغطيك من الجانبين.']]},
    {k:'clear',p:[-58,0],foes:[[-60,-4,3],[-52,8,2]],t:'طهّر القرية الغربية',say:[['سمر','حركة بين البيوت.']]},
    {k:'wreck',at:[[-34,8],[-22,-26]],foes:[[-32,6,2],[-24,-24,3]],t:'أسقط منصّتي الحراسة',hp:300,say:[['نوف','أسقطوا المنصّتين لنرسل الدعم.']]},
    {k:'clear',p:[4,6],foes:[[2,2,3],[8,14,2],[0,-8,2]],t:'خذ ساحة الحاويات',say:[['ياسر','الساحة مليئة بهم. خذ زاوية بعيدة.']]},
    {k:'clear',p:[48,2],foes:[[46,-4,2],[56,4,2],[52,14,1,'V']],t:'أقصِ مهندس الآلات',say:[['نوف','المهندس في البلدة الشرقية، ودرعه ثقيل.']]},
    {k:'go',p:[84,2],r:6,limit:60,t:'إلى نقطة الإخلاء شرقًا',say:[['نوف','سقط المهندس، لكنه أطلق الآلات نحو المدينة. عودوا!']]}]},
  {id:'metal',n:'ليلة المعدن',place:'السوق القديم',time:'11:05 ليلًا',map:'soukN',gun:'sayl',sec:'raad',att:{grip:'firm'},start:[-27,-23],mates:2,par:280,
   brief:'وصلت الآلات إلى السوق والناس في بيوتهم. ثبّت المدخل، ودمّر جهازي توجيهها، ولا تدعها تعبر النافورة.',
   steps:[
    {k:'clear',p:[-14,-3],foes:[[-10,-3,3,'m']],t:'أوقف أول الآلات',say:[['سمر','هذه ليست بشرًا. صوّب على الرأس.']]},
    {k:'hold',p:[0,5.5],r:8,sec:40,wave:{n:3,every:7,max:7,from:[[24,3],[-24,-3],[10,22],[-8,-22]],kind:'mr'},t:'ثبّت ساحة النافورة',say:[['نوف','البيوت خلفكم مأهولة. لا تتركوا الساحة.']]},
    {k:'wreck',at:[[-26,21],[27,-21]],foes:[[-20,14,2,'g'],[20,-13,2,'g']],wave:{n:2,every:11,max:6,from:[[0,20],[0,-22]],kind:'mrg'},t:'دمّر جهازي التوجيه',say:[['نوف','جهازان يوجّهانها، في ركنين متقابلين.']]},
    {k:'clear',p:[2,-6],foes:[[4,-8,2,'h'],[-4,-7,3,'r'],[8,3,2,'g']],t:'حطّم ما بقي منها',say:[['ياسر','الثقيلة بطيئة. ابقَ متحركًا.']]},
    {k:'go',p:[27,23],r:4,limit:70,t:'إلى السيارة',say:[['نوف','السوق آمن. زرعوا عبوات في محطة الجنوب. تحركوا!']]}]},
  {id:'count',n:'عدّ تنازلي',place:'محطة الجنوب',time:'02:45 ليلًا',map:'stationN',gun:'hubub',sec:'isar',att:{sight:'dot',mag:'fast'},start:[-34,-20],mates:2,par:260,
   brief:'ثلاث عبوات في المحطة، وقطار ركاب يصل قبل الفجر. لكل عبوة عدّاد. أبطلها بالترتيب، ثم احمِ السكة حتى يمرّ القطار.',
   steps:[
    {k:'use',p:[-16,-7.6],foes:[[-20,-11,2],[-10,-7.6,2]],limit:75,t:'أبطل العبوة الأولى على الرصيف',act:'أبطل العبوة',dur:4,prop:'bomb',say:[['نوف','العدّاد يعمل. لا وقت للحذر.']]},
    {k:'use',p:[4,-15.5],foes:[[4,-13,2],[10,-11,2]],limit:75,t:'أبطل العبوة الثانية في مبنى المحطة',act:'أبطل العبوة',dur:4,prop:'bomb',say:[['ياسر','بقي اثنتان. إلى مبنى المحطة.']]},
    {k:'use',p:[22,11.6],foes:[[14,8,2],[26,6,2,'g'],[20,0,2,'r']],limit:85,t:'أبطل العبوة الثالثة خلف المخازن',act:'أبطل العبوة',dur:4,prop:'bomb',say:[['سمر','الآلات تحرس الأخيرة!']]},
    {k:'live',p:[0,0],sec:50,wave:{n:3,every:8,max:7,from:[[32,0],[-32,0],[14,-18],[-14,18]],kind:'smrg'},t:'احمِ السكة حتى يمرّ القطار',say:[['نوف','القطار على الجسر بعد خمسين ثانية. اصمدوا.']]},
    {k:'go',p:[-33,19],r:4,t:'اجتمع بالفريق غربًا',say:[['نوف','مرّ القطار بسلام. بقي «الجبّار»، وهو في المرفأ.']]}]},
  {id:'titan',n:'الجبّار',place:'المرفأ الشرقي',time:'04:55 قبيل الفجر، عاصفة',map:'harborN@storm',gun:'zair',sec:'raad',att:{sight:'dot',mag:'ext'},start:[-31,0],mates:2,par:300,
   brief:'المعركة الأخيرة. «الجبّار» آلة بأربع أرجل، وقلبه المضيء نقطة ضعفه. اكسر حراسته، وأسقطه، ثم أغرق السفينة التي جاءت به.',
   steps:[
    {k:'clear',p:[-18,-10],foes:[[-18,-18,2],[-18,0,2,'r'],[-12,9,2]],t:'اكسر خط الدفاع الأول',say:[['نوف','هنا بدأ كل شيء، وهنا ينتهي.'],['ياسر','معك حتى النهاية.']]},
    {k:'wreck',at:[[-12.4,-7],[12.4,7]],foes:[[0,-9,2,'g'],[6,10,3]],wave:{n:2,every:12,max:6,from:[[28,-10],[22,18]],kind:'smr'},t:'اقطع الطاقة عن المستودع',say:[['نوف','مولّدان يغذّيان درعه. دمّرهما.']]},
    {k:'boss',p:[20,0],at:[24,-3],wave:{n:2,every:20,max:3,from:[[30,18],[-30,-18]],kind:'r'},t:'أسقط الجبّار',say:[['سمر','إنه... إنه أكبر من شاحنة!'],['نوف','صوّب على قلبه المضيء، واقفز حين يدهس.']],hint:'boss'},
    {k:'use',p:[24,-19.5],foes:[[14,-10,3]],t:'لغّم رصيف السفينة',act:'ازرع العبوة',dur:4,prop:'bomb',say:[['نوف','سقط! ضع العبوة عند السفينة.']]},
    {k:'go',p:[-31,19],r:4,limit:60,foes:[[-4,13,2]],t:'اهرب قبل الانفجار',say:[['ياسر','اركض! اركض!']]}]}];
const HINT={
  move:['W A S D للحركة، وShift للركض، ومسافة للقفز','المقبض الأيسر للحركة، وادفعه إلى الأعلى للركض'],
  stance:['C نصف جلسة، وZ انبطاح: الدقة أعلى والإصابة أصعب','زرّا نصف الجلسة والانبطاح يرفعان دقتك ويصعّبان إصابتك'],
  nade:['G قنبلة، وF لالتقاط سلاح من الأرض','زر القنبلة أسرع في تدمير المولّدات'],
  quiet:['Z انبطاح: لا يراك الحارس إلا من قرب. وV سكين','ازحف منبطحًا: لا يراك الحارس إلا من قرب'],
  boss:['مسافة للقفز فوق دهسته، والقلب المضيء نقطة ضعفه','اقفز فوق دهسته، وصوّب على قلبه المضيء']};
const C={
  DMG:[.28,.36,.5], sd:0, // sd: السقوط المتكرر في الخطوة نفسها يخفف الضرر قليلًا
  m:null, i:0, tg:[], few:false,
  key(){return S.camp||(S.camp={done:{}})},
  open(i){return i===0||!!this.key().done[CAMP[i-1].id]},
  next(){const i=CAMP.findIndex(m=>!this.key().done[m.id]);return i<0?CAMP.length-1:i},
  // ——— البداية ———
  begin(i){
    const M=this.m=CAMP[i],m=G.me;Object.assign(this,{mi:i,i:-1,deaths:0,shots:0,hits:0,alarm:false,total:0,lines:[],line:null,over:false,tg:[],prop:null,few:false,near:null});G.loot=[];G.pts=[];
    const p=G.map.near(...M.start);spawn(m,p);m.safe=G.time+4;this.step(0);this.face(this.goal());
    for(const n of['ياسر','سمر'].slice(0,M.mates)){const a=newBot(0,{name:n,gunId:n==='سمر'?'hubub':'saqr',att:{sight:'dot'}});spawn(a,this.hid(m.pos,3,true));a.yaw=m.yaw}
    UI.intro(M);
  },
  face(p){if(p){G.look.yaw=Math.atan2(-(p.x-G.me.pos.x),-(p.z-G.me.pos.z));G.look.pitch=0}},
  goal(){const s=this.s;if(!s)return null;const t=this.tg.filter(t=>t.hp>0);if(t.length){const m=G.me.pos;return t.slice().sort((a,b)=>Math.hypot(a.x-m.x,a.z-m.z)-Math.hypot(b.x-m.x,b.z-m.z))[0]}return s.p?{x:s.p[0],z:s.p[1]}:null},
  // ——— الخطوات ونقاط الحفظ ———
  step(i,again){
    const s=this.s=this.m.steps[i],m=G.me,W=G.map;this.i=i;this.t=0;this.u=0;this.using=false;this.hd=0;this.wt=2;this.near=null;this.clean();
    if(!again){this.sd=0;this.cp={x:m.pos.x,z:m.pos.z,yaw:G.look.yaw};for(const g of m.slots)if(g)g.res=Math.max(g.res,g.st.res);m.nades=Math.max(m.nades,2);UI.gun()}
    if(s.prop){const p=this.at=W.near(...s.p);this.prop=this.build(s.prop);this.prop.position.set(p.x,W.floor(p.x,p.z,.6),p.z);G.scene.add(this.prop)}else this.at=s.p&&{x:s.p[0],z:s.p[1]};
    if(s.k==='wreck')for(const q of s.at){const p=W.near(...q),o=this.build('gen');o.position.set(p.x,W.floor(p.x,p.z,.6),p.z);G.scene.add(o);const b={x0:p.x-.75,x1:p.x+.75,y0:0,y1:1.5,z0:p.z-.6,z1:p.z+.6,mat:'metal'};W.boxes.push(b);this.tg.push({x:p.x,z:p.z,hp:s.hp||240,o,b})}
    if(s.k==='boss'){const a=newActor(Mach.bossSpec(5));spawn(a,W.near(...s.at));a.safe=0;if(again&&this.bh<.5)a.hp=a.max*.5;this.bh=1;G.boss=a;Mach.sStomp();Snd.whoosh()}
    if(s.k==='tank')for(const t of W.tanks||[])t.cool=0;
    for(const[x,z,n,k]of s.foes||[])for(let j=0;j<n;j++)this.foe(x,z,k);
    if(!again)for(const l of s.say||[])this.lines.push(l);if(s.hint)UI.hint(HINT[s.hint][I.touch?1:0]);UI.obj(s.t);if(i&&!again){Snd.capture(true)}
  },
  clean(){for(const t of this.tg){G.scene.remove(t.o);this.unbox(t)}this.tg=[];if(this.prop){G.scene.remove(this.prop);this.prop=null}},
  unbox(t){const b=G.map.boxes,i=b.indexOf(t.b);if(i>=0)b.splice(i,1)},
  // موضع قريب لا يراه اللاعب
  hid(p,r,any){const W=G.map,e=eyeOf(G.me);let b=null;for(let i=0;i<14;i++){const q=W.near(p.x+rnd(-r,r),p.z+rnd(-r,r));if(any)return q;b=b||q;if(!W.clear(e,{x:q.x,y:1.4,z:q.z})&&Math.hypot(q.x-e.x,q.z-e.z)>7)return q;if(i>6)r+=1.5}return b},
  foe(x,z,k){
    const D=S.diff,kind=k&&k!=='V'?pick([...k]):'s';let a;
    if(kind==='s'){a=newBot(1,k==='V'?{name:'المهندس',max:340,gunId:'sayl',vip:true}:{});a.post={x,z};a.push=Math.random()<.4}
    else a=newActor(Mach.kindSpec({m:1,r:2,g:3,h:1}[kind],kind==='h',3+this.mi*.35));
    const p=this.t<.1&&this.i<=0&&!this.total?G.map.near(x+rnd(-2,2),z+rnd(-2,2)):this.hid({x,z},2.5);spawn(a,p);a.safe=0;a.calm=!!this.m.quiet&&!this.alarm;if(kind!=='s')a.ai.tgt=null;return a;
  },
  foes(){return G.actors.filter(a=>a.team!==0&&a.alive)},
  // ——— كل إطار ———
  tick(dt){
    const s=this.s,m=G.me,W=G.map;if(this.over)return;G.t+=dt;this.talk(dt);if(!m.alive)return;this.t+=dt;this.total+=dt;
    const f=this.foes(),d=this.at?Math.hypot(m.pos.x-this.at.x,m.pos.z-this.at.z):99;this.few=f.length<=3&&!(this.m.quiet&&!this.alarm);let ok=false;
    if(s.wave&&(this.wt-=dt)<=0){this.wt=s.wave.every;if(!(s.k==='live'&&s.sec-this.t<6))for(let j=0;j<s.wave.n&&this.foes().length<s.wave.max;j++)this.foe(...pick(s.wave.from),s.wave.kind)}
    if(s.k==='go')ok=d<s.r;
    if(s.k==='clear')ok=!f.length&&this.t>.5;
    if(s.k==='live')ok=this.t>=s.sec;
    if(s.k==='hold'){if(d<s.r)this.hd+=dt;ok=this.hd>=s.sec}
    if(s.k==='wreck')ok=!this.tg.some(t=>t.hp>0);
    if(s.k==='tank')ok=(W.tanks||[]).some(t=>t.cool>G.time);
    if(s.k==='boss')ok=!G.actors.some(a=>a.boss&&a.alive)&&this.t>1;
    if(s.k==='use'){const n=d<2.3;if(!n)this.using=false;if(this.using){this.u+=dt;if((this.ck=(this.ck||0)-dt)<=0){this.ck=.45;Snd.click(0,rnd(1500,2600))}ok=this.u>=s.dur}this.near=n&&!this.using?s.act:null}else this.near=null;
    this.loot(dt);UI.prompt(this.near||(G.near?'خذ '+G.near.g.st.n:null));
    if(s.limit&&this.t>s.limit)return this.fail('انتهى الوقت');
    // رفيق ابتعد كثيرًا يلحق من خلف اللاعب
    if((this.mt=(this.mt||0)-dt)<=0){this.mt=2;for(const a of G.actors)if(a.team===0&&!a.me&&a.alive&&Math.hypot(a.pos.x-m.pos.x,a.pos.z-m.pos.z)>24&&!W.clear(eyeOf(m),chestOf(a))){const p=this.hid(m.pos,8);a.pos.set(p.x,W.floor(p.x,p.z,0),p.z);a.ai.path=[];a.ai.i=0}}
    if(ok)this.i+1<this.m.steps.length?this.step(this.i+1):this.win();
  },
  take(){if(this.near){this.using=true;return}if(G.near)takeLoot()},
  loot(dt){
    const m=G.me;let n=null,nd=1.7;for(let i=G.loot.length-1;i>=0;i--){const l=G.loot[i],d=Math.hypot(l.x-m.pos.x,l.z-m.pos.z);if(d>nd)continue;const own=m.slots.find(g=>g&&g.id===l.g.id);
      if(own){if(own.res<own.st.res){own.res=Math.min(own.st.res,own.res+own.st.mag);Snd.click(0,1500);G.scene.remove(l.o);G.loot.splice(i,1);UI.gun()}}else{nd=d;n=l}}G.near=n;
  },
  drop(a){if(!a.gun||a.look.bot)return;const g={id:a.gun.id,att:a.gun.att,st:a.gun.st,camo:0x3b4448,rq:0};g.ammo=g.st.mag;g.res=g.st.mag;addLoot({x:a.pos.x,z:a.pos.z},'gun',g);const l=G.loot[G.loot.length-1];l.o.remove(l.o.children[l.o.children.length-1]);l.o.position.y=G.map.floor(a.pos.x,a.pos.z,a.pos.y+.2)+.06;l.o.rotation.set(0,rnd(6),0);l.o.children[0].rotation.z=Math.PI/2;if(G.loot.length>8)G.scene.remove(G.loot.shift().o)},
  // ——— أهداف التدمير ———
  hitWorld(p,by,dmg){if(!this.tg.length||!by||by.team!==0)return;for(const t of this.tg)if(t.hp>0&&Math.abs(p.x-t.x)<.85&&Math.abs(p.z-t.z)<.7&&p.y<1.7)this.hurt(t,dmg*(by.me?1:.2),by)},
  blast(p,r,dmg,by){if(by&&by.team===0)for(const t of this.tg)if(t.hp>0){const d=Math.hypot(p.x-t.x,p.z-t.z);if(d<r)this.hurt(t,dmg*1.6*(1-d/r*.6),by)}},
  hurt(t,v,by){t.hp-=v;if(by.me)UI.hit(false,t.hp<=0);FX.part(V3(t.x,1.1,t.z),4,0xffc060,2,1);if(t.hp<=0){this.unbox(t);t.o.visible=false;const c=V3(t.x,.8,t.z);later(.02,()=>explode(c,5,70,by,'المولّد'));const n=this.tg.filter(q=>q.hp>0).length;if(n)UI.obj(this.s.t+' (بقي '+n+')')}},
  build(k){
    const m=new Mesher(),V=0x24292b,S1=0x8d9394;
    if(k==='gen'){m.cb(0,.75,0,1.4,1.1,1.05,0xa23a24,'paint').cb(0,.12,0,1.5,.2,1.15,V,'paint').cb(0,1.36,0,1.2,.14,.85,V,'paint').cb(-.35,.95,-.535,.42,.3,.04,0x8fe8d8,'glow');for(let i=0;i<6;i++)m.cb(.35,.45+i*.12,-.54,.5,.05,.05,V,'paint').cb(0,.45+i*.12,.54,1,.05,.05,V,'paint');m.limb([.45,1.4,.2],[.45,1.9,.2],.07,.07,S1,'steel',12).limb([-.4,1.4,0],[-.4,1.62,0],.1,.1,0xff5a20,'glow',12);return m.build()}
    if(k==='desk'){m.cb(0,.74,0,1.3,.06,.65,0x7a5a3a,'wood');for(const x of[-.58,.58])for(const z of[-.26,.26])m.cb(x,.36,z,.06,.72,.06,V,'paint');m.cb(-.1,.79,0,.42,.03,.3,V,'paint').cb(-.1,.96,.15,.42,.3,.02,V,'paint').cb(-.1,.96,.136,.37,.25,.01,0x9fe8dc,'glow').cb(.4,.8,-.05,.24,.05,.32,0xe6dcc0).cb(.4,.84,-.04,.2,.03,.28,0xb8472f);return m.build()}
    if(k==='bug'){m.cb(0,.5,0,.7,1,.45,0x55605a,'paint').cb(0,.62,-.235,.5,.5,.02,V,'paint').cb(.1,.72,-.25,.12,.05,.02,0x7fffb0,'glow').limb([.2,1,.1],[.2,1.7,.1],.015,.008,V,'steel',6);return m.build()}
    m.cb(0,.2,0,.62,.3,.4,V,'paint');for(let i=0;i<4;i++)m.limb([-.21+i*.14,.36,-.16],[-.21+i*.14,.36,.16],.06,.06,0xc7a25a,'plain',10);m.cb(0,.46,0,.26,.1,.18,0x3a4144,'paint').cb(0,.52,0,.18,.015,.09,0xff3a20,'glow');return m.build();
  },
  // ——— التخفي ———
  sees(a,t){const d=t.prone?6.5:t.crouch?12:t.spd>5.5?30:21;return d},
  spot(a){a.sus=(a.sus||0)+.28;this.eye=G.time+1;if(a.sus>=1){this.raise();return true}return false},
  raise(){if(this.alarm)return;this.alarm=true;for(const a of G.actors)if(a.calm)a.calm=false;UI.toast('كُشف أمرك: الإمداد قادم');Snd.capture(false);later(4,()=>{if(G.state==='play'&&G.mode==='camp'&&this.m.quiet)for(let i=0;i<3;i++){const a=this.foe(...pick([[-30,18],[30,-18],[0,20]]));a.push=true}})},
  noise(p,r){if(G.mode==='camp'&&this.m.quiet&&!this.alarm&&G.actors.some(a=>a.calm&&a.alive&&Math.hypot(a.pos.x-p.x,a.pos.z-p.z)<r))this.raise()},
  // أقرب ثلاثة يصوّبون بدقة، والباقون رميهم للضغط لا للإصابة
  heat(a){const m=G.me.pos,d=a.pos.distanceTo(m);let n=0;for(const b of G.actors)if(b!==a&&b.alive&&b.team!==0&&b.ai&&b.ai.vis&&b.ai.tgt===G.me&&b.pos.distanceTo(m)<d)n++;return n<3?1:2.6},
  // ——— وجهة كل مقاتل ———
  aim(a){
    const W=G.map,m=G.me.pos,q=(p,r)=>{for(let i=0;i<8;i++){const x=p.x+rnd(-r,r),z=p.z+rnd(-r,r);if(W.free(x,z))return{x,z}}return W.near(p.x,p.z)};
    if(a.team===0){const g=this.goal(),d=g?Math.hypot(g.x-m.x,g.z-m.z):0,k=g&&d>4?Math.min(4,d*.3)/d:0;return q({x:m.x+(g?(g.x-m.x)*k:0),z:m.z+(g?(g.z-m.z)*k:0)},4)}
    if(a.post&&(a.calm||!a.push&&this.t<32&&!this.few))return q(a.post,a.calm?7:4.5);return q(m,6);
  },
  // ——— الحوار ———
  talk(dt){if(this.line){this.lt-=dt;if(this.lt<=0){this.line=null;UI.sub(null)}}else if(this.lines.length&&G.t>2.6){this.line=this.lines.shift();this.lt=1.4+this.line[1].length*.062;UI.sub(this.line);Snd.radio()}},
  // ——— السقوط والعودة إلى نقطة الحفظ ———
  fail(why){if(this.over)return;this.over=true;if(G.boss)this.bh=G.boss.hp/G.boss.max;const m=G.me;if(m.alive){m.alive=false;m.dead=G.time;G.killer=null;I.fire=false}this.deaths++;this.sd++;UI.lost(why);later(2.6,()=>this.retry())},
  retry(){
    if(G.state!=='play')return;for(const a of G.actors.slice())if(!a.me&&(a.team!==0||!a.alive))a.team!==0?removeActor(a):spawn(a,this.hid(this.cp,3,true));for(const n of G.nades)G.scene.remove(n.m);G.nades=[];Q.length=0;G.boss=null;Mach.wipe();
    const m=G.me,keep=m.slots;spawn(m,G.map.near(this.cp.x,this.cp.z));m.slots=keep;G.look.yaw=this.cp.yaw;m.safe=G.time+3;this.alarm=false;this.over=false;this.lines=[];this.line=null;UI.sub(null);UI.lost(null);this.step(this.i,true);for(const a of G.actors)if(a.team===0&&!a.me){const p=this.hid(m.pos,3,true);a.pos.set(p.x,0,p.z);a.ai.path=[]}
  },
  // ——— النهاية ———
  win(){
    this.over=true;this.clean();if(this.m.id==='titan'){const at=[[4,-40],[-14,-42],[18,-40],[-24,-38]];at.forEach((p,i)=>later(i*.35,()=>{const c=V3(p[0],4,p[1]);FX.boom(c);FX.puff(c,4,16,2.4,0xff9a4a,true)}))}
    UI.obj(null);UI.prompt(null);later(this.m.id==='titan'?2.4:.9,()=>{
      G.state='end';const m=G.me,K=this.key(),old=S.xp,t=this.total,o=K.done[this.m.id]||{},star=1+(t<=this.m.par?1:0)+(this.deaths<=1?1:0),first=!K.done[this.m.id];
      K.done[this.m.id]={s:Math.max(star,o.s||0),t:Math.min(t,o.t||1e9)};const xp=(first?600:200)+star*100+m.k*10;S.xp+=xp;S.st.m++;S.st.w++;mission('wins');save();Snd.end(true);if(document.exitPointerLock)document.exitPointerLock();
      UI.debrief({xp,old,star,t,acc:this.shots?Math.min(1,this.hits/this.shots):0});});
  }
};
// ——— الطقس: مطر وبرق، أو غبار ———
const Weather={
  step(t,dt){const W=G.map,T=W&&W.theme;if(!T||!T.rain&&!T.dust)return;let r=W.fall;
    if(!r){const n=T.rain?700:420,g=new THREE.BufferGeometry(),p=new Float32Array(n*(T.rain?6:3)),R=T.rain?16:22;for(let i=0;i<n;i++){const x=rnd(-R,R),y=rnd(0,12),z=rnd(-R,R);if(T.rain)p.set([x,y,z,x+.03,y+.42,z+.02],i*6);else p.set([x,y,z],i*3)}g.setAttribute('position',new THREE.BufferAttribute(p,3));
      r=W.fall=T.rain?new THREE.LineSegments(g,new THREE.LineBasicMaterial({color:0x9fc0c8,transparent:true,opacity:.3,depthWrite:false})):new THREE.Points(g,new THREE.PointsMaterial({color:0xdcb888,size:.05,transparent:true,opacity:.55,depthWrite:false}));r.frustumCulled=false;r.R=R;r.n=n;W.group.add(r);W.bolt=t+6}
    const a=r.geometry.attributes.position,p=a.array,c=G.cam.position,R=r.R;r.position.set(c.x,Math.max(0,c.y-5),c.z);
    if(T.rain){for(let i=0;i<r.n;i++){const j=i*6;p[j+1]-=17*dt;p[j+4]-=17*dt;if(p[j+1]<-.5){p[j+1]+=12;p[j+4]+=12}}
      if(t>W.bolt){W.bolt=t+rnd(7,16);W.fl=.32;later(rnd(.6,2),()=>Snd.thunder())}W.fl=Math.max(0,(W.fl||0)-dt);W.sun.intensity=T.sunI*(W.fl>.22||W.fl>.02&&W.fl<.12?3.6:1)}
    else for(let i=0;i<r.n;i++){const j=i*3;p[j]+=(5+i%5)*dt;p[j+1]+=Math.sin(t*2+i)*.5*dt;p[j+2]+=1.6*dt;if(p[j]>R)p[j]-=2*R;if(p[j+2]>R)p[j+2]-=2*R}
    a.needsUpdate=true}
};
