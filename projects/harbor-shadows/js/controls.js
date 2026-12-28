'use strict';
// الأزرار القابلة للتغيير: لوحة المفاتيح والفأرة، وذراع التحكم، وأزرار اللمس
const ACT=[['fwd','للأمام','KeyW'],['back','للخلف','KeyS'],['left','لليسار','KeyA'],['right','لليمين','KeyD'],['run','ركض','ShiftLeft',10],['jump','قفز','Space',0],['crouch','نصف جلسة وانزلاق','KeyC',1],['prone','انبطاح وارتماء','KeyZ',-1],
  ['fire','إطلاق','Mouse0',7],['ads','تصويب','Mouse2',6],['reload','تلقيم','KeyR',2],['swap','تبديل السلاح','KeyQ',3],['w1','السلاح الأساسي','Digit1'],['w2','السلاح الثانوي','Digit2'],['nade','قنبلة','KeyG',4],['melee','سكين','KeyV',11],['take','تنفيذ الهدف والالتقاط','KeyF',14],
  ['leanL','ميل إلى اليسار','KeyT',-1],['leanR','ميل إلى اليمين','KeyY',-1],
  ['skill','المهارة','KeyE',5],['st0','رادار','Digit3',12],['st1','غارة','Digit4',15],['st2','مسيّرة','Digit5',13],['score','النتائج','Tab',8],['pause','إيقاف مؤقت','KeyP',9]];
const Ctl={
  cap:null,runT:false,
  PN:['الزر السفلي','الزر الأيمن','الزر الأيسر','الزر العلوي','LB / L1','RB / R1','LT / L2','RT / R2','Select','Start','ضغط العصا اليسرى','ضغط العصا اليمنى','السهم العلوي','السهم السفلي','السهم الأيسر','السهم الأيمن','زر الشعار'],
  KN:{Space:'مسافة',ShiftLeft:'Shift',ShiftRight:'Shift الأيمن',ControlLeft:'Ctrl',ControlRight:'Ctrl الأيمن',AltLeft:'Alt',AltRight:'Alt الأيمن',Enter:'Enter',Tab:'Tab',CapsLock:'Caps Lock',Backspace:'Backspace',ArrowUp:'السهم العلوي',ArrowDown:'السهم السفلي',ArrowLeft:'السهم الأيسر',ArrowRight:'السهم الأيمن',Mouse0:'زر الفأرة الأيسر',Mouse1:'زر الفأرة الأوسط',Mouse2:'زر الفأرة الأيمن',Mouse3:'زر الفأرة الجانبي 1',Mouse4:'زر الفأرة الجانبي 2',WheelUp:'العجلة للأعلى',WheelDown:'العجلة للأسفل',Backquote:'`',Minus:'-',Equal:'=',BracketLeft:'[',BracketRight:']',Semicolon:';',Quote:"'",Comma:',',Period:'.',Slash:'/',Backslash:'\\'},
  row:a=>ACT.find(r=>r[0]===a),
  key(a){const k=S.keys[a];return k===undefined?this.row(a)[2]:k},
  btn(a){const k=S.pad[a];return k===undefined?this.row(a)[3]:k},
  name(c){return c?this.KN[c]||c.replace(/^Key|^Digit/,'').replace('Numpad','Num '):'بلا'},
  // نص فيه {action} يصبح اسم الزر الحالي
  txt(s){return s.replace(/\{(\w+)\}/g,(_,a)=>this.name(this.key(a)))},
  held(a){return !!I.keys[this.key(a)]},
  // تعيين زر مستخدم: يأخذ الفعل الآخر الزر القديم، فلا يبقى فعلان على زر واحد
  bind(kind,a,v){const get=kind==='pad'?'btn':'key',L=kind==='pad'?S.pad:S.keys,old=this[get](a),o=ACT.find(r=>r[0]!==a&&(kind!=='pad'||r[3]!==undefined)&&this[get](r[0])===v);if(o)L[o[0]]=old;L[a]=v;save();return o&&o[1]},
  start(kind,a){this.cap={kind,a};UI.reset()},
  done(v){const c=this.cap;if(!c)return;this.cap=null;let t='';if(v!==null){const o=this.bind(c.kind,c.a,v);if(o)t='انتقل الزر السابق إلى: '+o}UI.reset(c);UI.note(t);Snd.ui()},
  keycap(e){ // يلتقط المفتاح أو زر الفأرة التالي قبل أن يصل إلى القوائم
    if(!this.cap)return false;e.preventDefault();e.stopImmediatePropagation();if(e.type==='keydown'&&e.code==='Escape'){this.done(null);return true}
    if(this.cap.kind==='pad'){return true}
    if(e.type==='keydown'){if(!e.code||e.repeat)return true;this.done(e.code)}else if(e.type==='wheel')this.done(e.deltaY<0?'WheelUp':'WheelDown');else{this.eat=true;setTimeout(()=>this.eat=false,350);this.done('Mouse'+e.button)}return true},
  down(c){
    I.keys[c]=true;const r=ACT.find(r=>this.key(r[0])===c);if(!r)return;const a=r[0],s=S.set;
    if(a==='fire')I.fire=true;else if(a==='ads')I.ads=s.adsTog?!I.ads:true;else if(a==='run'){if(s.runTog)this.runT=!this.runT}
    else if(a==='crouch'&&!s.crTog){if(G.me&&!G.me.crouch)I.crouchTap=true}else if(a==='w1'){if(G.me.slots[0]&&!G.glide)setSlot(0)}else if(a==='w2'){if(!G.glide)setSlot(1)}else if(press[a])press[a]()},
  up(c){
    I.keys[c]=false;const r=ACT.find(r=>this.key(r[0])===c);if(!r)return;const a=r[0],s=S.set;if(a==='fire')I.fire=false;if(a==='ads'&&!s.adsTog)I.ads=false;if(a==='score')$('board').hidden=true;
    if(a==='crouch'){I.cb=false;if(!s.crTog&&G.state==='play'&&G.me&&G.me.crouch&&!G.me.prone)stance(0)}},
  // ——— محرر أزرار اللمس ———
  TB:[['bFire','إطلاق'],['bFire2','إطلاق أيسر'],['bAds','تصويب'],['bJump','قفز'],['bCr','نصف جلسة'],['bPr','انبطاح'],['bRel','تلقيم'],['bNade','قنبلة'],['bMel','سكين'],['bLnL','ميل يسارًا'],['bLnR','ميل يمينًا'],['gun','السلاح'],['streaks','المكافآت'],['stick','الحركة والركض'],['life','الصحة'],['bPause','إيقاف مؤقت']],
  layout(){
    document.documentElement.style.setProperty('--op',S.set.btnOp);document.body.classList.toggle('lefty',this.right());
    for(const[id]of this.TB){const e=$(id),o=S.touch[id],s=e.style;for(const k of['left','top','right','bottom','transform','margin','visibility'])s[k]='';if(!o)continue;
      if(o.x!==undefined){s.left=`calc(var(--W)*${o.x})`;s.top=`calc(var(--H)*${o.y})`;s.right=s.bottom='auto';s.margin='0'}
      s.transform=(o.x!==undefined?'translate(-50%,-50%) ':id==='gun'?'translateX(-50%) ':'')+`scale(${o.s||1})`;if(o.h&&!this.ed)s.visibility='hidden'}},
  // مركز المقبض في إطار اللعبة
  home(){const o=S.touch.stick;if(o&&o.x!==undefined)return{x:o.x*G.w,y:o.y*G.h};const e=$('stick');return{x:e.offsetLeft+e.offsetWidth/2,y:e.offsetTop+e.offsetHeight/2}},
  right(){const o=S.touch.stick;return !!o&&o.x>.5},
  rect(e){const r=e.getBoundingClientRect();return G.rot?{x:r.top,y:innerWidth-r.right,w:r.height,h:r.width}:{x:r.left,y:r.top,w:r.width,h:r.height}},
  edit(from){
    this.ed={from,sel:'bFire'};const h=$('hud');this.ed.cls=h.className;this.ed.hid=h.hidden;this.ed.old=JSON.stringify(S.touch);h.className='touch edit';h.hidden=false;for(const i of['lobby','pause'])$(i).hidden=true;$('edit').hidden=false;this.layout();this.pick('bFire')},
  pick(id){this.ed.sel=id;for(const[i]of this.TB)$(i).classList.toggle('sel',i===id);const o=S.touch[id]||{};$('edn').textContent=this.TB.find(t=>t[0]===id)[1];$('eds').value=o.s||1;$('edo').value=S.set.btnOp;$('edh').textContent=o.h?'إظهار':'إخفاء';$('edh').disabled=['bPause','stick','bFire','life'].includes(id);$(id).classList.toggle('hid',!!o.h)},
  drop(id,x,y){const r=this.rect($(id)),o=S.touch[id]||(S.touch[id]={}),q=6;o.x=+(clamp(x,r.w/2+q,G.w-r.w/2-q)/G.w).toFixed(4);o.y=+(clamp(y,r.h/2+q,G.h-r.h/2-q)/G.h).toFixed(4);this.layout()},
  close(keep){const d=this.ed;if(!d)return;if(!keep)S.touch=JSON.parse(d.old);this.ed=null;for(const[i]of this.TB)$(i).classList.remove('sel','hid');save();this.layout();$('hud').className=d.cls;$('hud').hidden=d.hid;$('edit').hidden=true;$(d.from).hidden=false},
  init(){
    const cap=e=>this.keycap(e);for(const t of['keydown','mousedown','wheel'])addEventListener(t,cap,{capture:true,passive:false});
    addEventListener('click',e=>{if(this.eat){this.eat=false;e.preventDefault();e.stopImmediatePropagation()}},true);addEventListener('contextmenu',e=>{if(this.cap||this.eat)e.preventDefault()},true);
    const h=$('hud');let g=null;
    h.addEventListener('pointerdown',e=>{if(!this.ed)return;const b=this.TB.map(t=>$(t[0])).find(x=>x.contains(e.target));if(!b)return;e.preventDefault();e.stopPropagation();this.pick(b.id);const r=this.rect(b),c=pt(e);g={id:e.pointerId,b:b.id,dx:r.x+r.w/2-c.x,dy:r.y+r.h/2-c.y,x:c.x,y:c.y,mv:false};try{h.setPointerCapture(e.pointerId)}catch(_){}},true);
    h.addEventListener('pointermove',e=>{if(!g||e.pointerId!==g.id)return;const c=pt(e);if(!g.mv&&Math.hypot(c.x-g.x,c.y-g.y)<5)return;g.mv=true;this.drop(g.b,c.x+g.dx,c.y+g.dy)},true);
    for(const t of['pointerup','pointercancel'])h.addEventListener(t,()=>g=null,true);
    $('eds').addEventListener('input',e=>{const i=this.ed.sel,o=S.touch[i]||(S.touch[i]={});o.s=+e.target.value;this.layout();if(o.x!==undefined)this.drop(i,o.x*G.w,o.y*G.h)});
    $('edo').addEventListener('input',e=>{S.set.btnOp=+e.target.value;this.layout()});
    $('edh').onclick=()=>{const i=this.ed.sel,o=S.touch[i]||(S.touch[i]={});o.h=o.h?0:1;this.layout();this.pick(i)};
    $('edr').onclick=()=>{S.touch={};S.set.btnOp=1;this.layout();this.pick(this.ed.sel)};
    // صورة معكوسة: الحركة يمينًا والإطلاق يسارًا
    $('edl').onclick=()=>{S.touch={};this.layout();for(const[i]of this.TB)if(i!=='bPause'&&i!=='gun'){const r=this.rect($(i));S.touch[i]={x:+(1-(r.x+r.w/2)/G.w).toFixed(4),y:+((r.y+r.h/2)/G.h).toFixed(4)}}this.layout();this.pick(this.ed.sel)};
    $('edk').onclick=()=>this.close(true);$('edx').onclick=()=>this.close(false);this.layout()}
};
