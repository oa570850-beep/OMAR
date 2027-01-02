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
  // ——— محرر أزرار اللمس: كل عنصر على الشاشة ينتقل ويتغير حجمه ووضوحه ———
  TB:[['bFire','إطلاق'],['bFire2','إطلاق أيسر'],['bAds','تصويب'],['stick','الحركة والركض'],['bRun2','ركض منفصل'],['bJump','قفز'],['bJump2','قفز أيسر'],['bCr','نصف جلسة'],['bPr','انبطاح'],['bLnL','ميل يسارًا'],['bLnR','ميل يمينًا'],['bRel','تلقيم'],['bNade','قنبلة'],['bMel','سكين'],['bSwap','تبديل السلاح'],['gun','السلاح والذخيرة'],['streaks','المكافآت والمهارة'],['life','الصحة'],['mm','الخريطة'],['top','النتيجة والوقت'],['bPause','إيقاف مؤقت'],['bSet','الإعدادات']],
  // أزرار إضافية مخفية حتى يُظهرها اللاعب، وأزرار لا تُخفى كي لا يعلق أحد
  EX:['bRun2','bSwap'],PAIR:{bFire:'bFire2',bFire2:'bFire',bPause:'bSet',bSet:'bPause'},
  // يُزال أي زر إلا مقبض الحركة، وآخر زر إطلاق، وآخر زر يفتح الإعدادات
  can(id){const p=this.PAIR[id];return id!=='stick'&&(!p||!this.off(p))},
  seen(id){return id&&!this.off(id)?id:this.TB.find(([i])=>!this.off(i))[0]},
  off(id){const o=S.touch[id];return o&&o.h!==undefined?!!o.h:this.EX.includes(id)},
  layout(){
    document.documentElement.style.setProperty('--op',S.set.btnOp);document.body.classList.toggle('lefty',this.right());
    for(const[id]of this.TB){const e=$(id),o=S.touch[id]||{},s=e.style;for(const k of['left','top','right','bottom','transform','margin','visibility','opacity'])s[k]='';
      if(o.x!==undefined){s.left=`calc(var(--W)*${o.x})`;s.top=`calc(var(--H)*${o.y})`;s.right=s.bottom='auto';s.margin='0'}
      if(o.x!==undefined||o.s)s.transform=(o.x!==undefined?'translate(-50%,-50%) ':id==='gun'||id==='top'?'translateX(-50%) ':'')+`scale(${o.s||1})`;
      if(o.o)s.opacity=o.o*S.set.btnOp;const h=this.off(id);e.classList.toggle('hid',h);if(h)s.visibility='hidden'}},
  // مركز المقبض في إطار اللعبة
  home(){const o=S.touch.stick;if(o&&o.x!==undefined)return{x:o.x*G.w,y:o.y*G.h};const e=$('stick');return{x:e.offsetLeft+e.offsetWidth/2,y:e.offsetTop+e.offsetHeight/2}},
  right(){const o=S.touch.stick;return !!o&&o.x>.5},
  size(){const o=S.touch.stick;return o&&o.s||1},
  rect(e){const r=e.getBoundingClientRect();return G.rot?{x:r.top,y:innerWidth-r.right,w:r.height,h:r.width}:{x:r.left,y:r.top,w:r.width,h:r.height}},
  // ترتيبات جاهزة: [المركز الأفقي، العمودي، الحجم] كنسبة من الشاشة
  PRE:{
    orig:()=>({}),
    two:()=>({bFire:{x:.8,y:.62,s:1.3},bFire2:{h:1},bJump2:{h:1},bAds:{x:.932,y:.44,s:.72},bJump:{x:.93,y:.67,s:.85},bCr:{x:.93,y:.89,s:.85},bPr:{x:.835,y:.9,s:.9},bRel:{x:.75,y:.88,s:1},bNade:{x:.686,y:.7,s:1},bMel:{x:.68,y:.86,s:1},bLnL:{x:.75,y:.36,s:.65},bLnR:{x:.835,y:.34,s:.65}}),
    small:()=>Object.fromEntries(Ctl.TB.filter(([i])=>/^b/.test(i)&&!Ctl.EX.includes(i)&&!/bPause|bSet/.test(i)).map(([i])=>[i,{s:.72}]).concat([['stick',{s:.85}],['mm',{s:.85}]])),
    left:()=>null},
  preset(k){
    this.push();S.touch=k==='left'?S.touch:this.PRE[k]();this.layout();
    // صورة معكوسة لما على الشاشة: الحركة يمينًا والإطلاق يسارًا
    if(k==='left'){const N={};for(const[i]of this.TB){const o=S.touch[i]||{};if(['bPause','bSet','gun','top','life','mm'].includes(i)){if(S.touch[i])N[i]=o;if(i!=='mm'&&i!=='bPause'&&i!=='bSet')continue}const r=this.rect($(i));N[i]=Object.assign({},o,{x:+(1-(r.x+r.w/2)/G.w).toFixed(4),y:+((r.y+r.h/2)/G.h).toFixed(4)})}S.touch=N;this.layout()}
    this.pick(this.ed.sel)},
  // ثلاثة ترتيبات محفوظة يتنقل اللاعب بينها
  slot(i){if(i===(S.li||0))return;S.lays=S.lays||[];S.lays[S.li||0]=S.touch;S.li=i;S.touch=S.lays[i]||{};if(this.ed){this.ed.undo=[];this.layout();this.pick(this.ed.sel)}else{this.layout();save()}},
  push(){const u=this.ed.undo,j=JSON.stringify(S.touch);if(u[u.length-1]!==j)u.push(j);if(u.length>40)u.shift();$('edu').disabled=false},
  undo(){const j=this.ed.undo.pop();if(j){const h=this.TB.filter(([i])=>this.off(i));S.touch=JSON.parse(j);this.layout();const b=h.find(([i])=>!this.off(i));this.pick(b?b[0]:this.ed.sel)}},
  pic(i){const e=$(i),n={gun:'swap',streaks:'radar',life:'heart',mm:'map',top:'clock'}[i]||e.dataset.i;return SIL[n]?sil(n):ico(n)},
  remove(){const i=this.ed.sel;if(!this.can(i))return;this.push();(S.touch[i]||(S.touch[i]={})).h=1;this.layout();this.pick(i);
    // لا يبقى زر محدد، كي لا تزيل ضغطة مزدوجة زرًا آخر
    $(this.ed.sel).classList.remove('sel');for(const[q]of this.TB)$(q).classList.remove('ovl');$('edn').textContent='اختر زرًا';for(const q of['edh','eds','edb','ed1'])$(q).disabled=true;$('edw').textContent='أُزيل «'+this.TB.find(t=>t[0]===i)[1]+'». لإعادته: تراجع، أو خيارات'},
  add(i){this.push();(S.touch[i]||(S.touch[i]={})).h=0;this.layout();this.pick(i)},
  edit(from){
    const h=$('hud');this.ed={from,sel:'bFire',undo:[],cls:h.className,hid:h.hidden,old:JSON.stringify([S.touch,S.lays||[],S.li||0,S.set.btnOp])};h.className='touch edit';h.hidden=false;for(const i of['lobby','pause'])$(i).hidden=true;const e=$('edit');e.hidden=false;e.style.left=e.style.top='';this.more(false);if(!$('gn').textContent){$('gn').textContent='صقر-7';$('am').textContent='30';$('rs').textContent='120'}if(!$('sc').textContent){$('sl').textContent=$('sr').textContent='0';$('sc').textContent='8:00'}this.layout();this.pick('bFire')},
  pick(id){id=this.seen(id);this.ed.sel=id;for(const[i]of this.TB)$(i).classList.toggle('sel',i===id);const o=S.touch[id]||{},R=this.TB.filter(([i])=>this.off(i));$('edn').textContent=this.TB.find(t=>t[0]===id)[1];$('edr').hidden=!R.length;$('edl').innerHTML=R.map(([i,n])=>`<button data-add="${i}" aria-label="إضافة ${n}" title="${n}">${this.pic(i)}${/2$/.test(i)&&i!=='bRun2'?'<small>أيسر</small>':''}</button>`).join('');$('eds').value=o.s||1;$('edb').value=o.o||1;$('edo').value=S.set.btnOp;$('edh').disabled=!this.can(id);for(const q of['eds','edb','ed1'])$(q).disabled=false;$('edu').disabled=!this.ed.undo.length;
    document.querySelectorAll('[data-slot]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.slot===(S.li||0)));this.over();this.fit()},
  fit(){const e=$('edit');if(e.classList.contains('open')&&e.offsetTop+e.offsetHeight>G.h)e.style.top=Math.max(0,G.h-e.offsetHeight-4)+'px'},
  more(v){$('edit').classList.toggle('open',v);$('edm').setAttribute('aria-expanded',v);$('edm').setAttribute('aria-label',v?'طيّ الخيارات':'خيارات');this.fit()},
  // تنبيه إن غطّى الزر زرًا آخر
  over(){const id=this.ed.sel,a=this.rect($(id)),L=[];for(const[i,n]of this.TB){const e=$(i);let bad=false;if(i!==id&&!this.off(i)&&!this.off(id)){const b=this.rect(e),w=Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x),h=Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y);bad=w>0&&h>0&&w*h>.3*Math.min(a.w*a.h,b.w*b.h);if(bad)L.push(n)}e.classList.toggle('ovl',bad)}
    $('edw').textContent=L.length?'فوق زر آخر: '+L.slice(0,2).join('، '):this.can(id)?'اسحب أي زر إلى مكانه. هذا الشريط يُسحب أيضًا':id==='stick'?'مقبض الحركة لا يُزال':'لا يُزال قبل إعادة الزر الآخر المماثل له'},
  // المركز يلتصق بمحاذاة الأزرار الأخرى ومنتصف الشاشة
  snap(id,x,y){let gx=null,gy=null,dx=7,dy=7;const T=[[G.w/2,-99]];for(const[i]of this.TB)if(i!==id&&!this.off(i)){const r=this.rect($(i));T.push([r.x+r.w/2,r.y+r.h/2])}
    for(const[X,Y]of T){if(Math.abs(X-x)<dx){dx=Math.abs(X-x);gx=X}if(Math.abs(Y-y)<dy){dy=Math.abs(Y-y);gy=Y}}for(const[e,v,p]of[['egx',gx,'left'],['egy',gy,'top']]){$(e).hidden=v===null;if(v!==null)$(e).style[p]=v+'px'}return[gx===null?x:gx,gy===null?y:gy]},
  drop(id,x,y){const r=this.rect($(id)),o=S.touch[id]||(S.touch[id]={}),q=2;o.x=+(clamp(x,r.w/2+q,G.w-r.w/2-q)/G.w).toFixed(4);o.y=+(clamp(y,r.h/2+q,G.h-r.h/2-q)/G.h).toFixed(4);this.layout()},
  close(keep){const d=this.ed;if(!d)return;if(!keep)[S.touch,S.lays,S.li,S.set.btnOp]=JSON.parse(d.old);this.ed=null;for(const[i]of this.TB)$(i).classList.remove('sel','ovl');save();this.layout();$('hud').className=d.cls;$('hud').hidden=d.hid;$('edit').hidden=true;$(d.from).hidden=false;if(d.from==='pause')$('pset').innerHTML=UI.p_set()},
  init(){
    const cap=e=>this.keycap(e);for(const t of['keydown','mousedown','wheel'])addEventListener(t,cap,{capture:true,passive:false});
    addEventListener('click',e=>{if(this.eat){this.eat=false;e.preventDefault();e.stopImmediatePropagation()}},true);addEventListener('contextmenu',e=>{if(this.cap||this.eat)e.preventDefault()},true);
    const h=$('hud'),E=$('edit');let g=null;const end=()=>{if(g&&g.mv)this.over();g=null;E.classList.remove('drag');$('egx').hidden=$('egy').hidden=true};
    h.addEventListener('pointerdown',e=>{if(!this.ed)return;e.preventDefault();e.stopPropagation();if(g)return;const c=pt(e);let b=null,bd=1e9;
      // الأقرب مركزًا يفوز عند التداخل، والزر المحدد أولًا
      for(const[i]of this.TB){if(this.off(i))continue;const r=this.rect($(i));if(c.x<r.x||c.y<r.y||c.x>r.x+r.w||c.y>r.y+r.h)continue;const d=Math.hypot(r.x+r.w/2-c.x,r.y+r.h/2-c.y)/(r.w+r.h)*(i===this.ed.sel?.5:1);if(d<bd){bd=d;b=$(i)}}if(!b)return;
      this.pick(b.id);const r=this.rect(b);g={id:e.pointerId,b:b.id,dx:r.x+r.w/2-c.x,dy:r.y+r.h/2-c.y,x:c.x,y:c.y,mv:false};try{h.setPointerCapture(e.pointerId)}catch(_){}},true);
    h.addEventListener('pointermove',e=>{if(!g||e.pointerId!==g.id)return;const c=pt(e);if(!g.mv){if(Math.hypot(c.x-g.x,c.y-g.y)<5)return;this.push();E.classList.add('drag')}g.mv=true;this.drop(g.b,...this.snap(g.b,c.x+g.dx,c.y+g.dy))},true);
    for(const t of['pointerup','pointercancel'])h.addEventListener(t,end,true);
    // لوحة المحرر نفسها تُسحب من عنوانها
    let q=null;$('edg').addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;e.preventDefault();const c=pt(e),r=this.rect(E);q={x:c.x-r.x-r.w/2,y:c.y-r.y,w:r.w,h:r.h};$('edg').setPointerCapture(e.pointerId)});
    $('edg').addEventListener('pointermove',e=>{if(!q)return;const c=pt(e);E.style.left=clamp(c.x-q.x,q.w/2,G.w-q.w/2)+'px';E.style.top=clamp(c.y-q.y,0,G.h-q.h)+'px'});for(const t of['pointerup','pointercancel'])$('edg').addEventListener(t,()=>q=null);
    const O=()=>{const i=this.ed.sel;return S.touch[i]||(S.touch[i]={})};for(const i of['eds','edb'])$(i).addEventListener('pointerdown',()=>this.push());
    $('eds').addEventListener('input',e=>{const o=O();o.s=+e.target.value;this.layout();if(o.x!==undefined)this.drop(this.ed.sel,o.x*G.w,o.y*G.h);this.over()});
    $('edb').addEventListener('input',e=>{O().o=+e.target.value;this.layout()});$('edo').addEventListener('input',e=>{S.set.btnOp=+e.target.value;this.layout()});
    $('edh').onclick=()=>this.remove();
    $('ed1').onclick=()=>{this.push();const i=this.ed.sel;delete S.touch[i];if(this.EX.includes(i))S.touch[i]={h:0};this.layout();this.pick(this.ed.sel)};$('edu').onclick=()=>this.undo();$('edm').onclick=()=>this.more(!E.classList.contains('open'));
    const st=d=>()=>{const L=this.TB.filter(([i])=>!this.off(i)),i=L.findIndex(t=>t[0]===this.ed.sel);this.pick(L[(i+d+L.length)%L.length][0])};$('edp').onclick=st(-1);$('edq').onclick=st(1);
    E.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;Snd.ui();if(b.dataset.pre)this.preset(b.dataset.pre);if(b.dataset.slot)this.slot(+b.dataset.slot);if(b.dataset.add)this.add(b.dataset.add);if(b.dataset.pre||b.dataset.slot)$('edw').textContent=b.getAttribute('aria-label')});
    $('edk').onclick=()=>this.close(true);$('edx').onclick=()=>this.close(false);this.layout()
  }
};
