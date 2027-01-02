'use strict';
// الواجهة: الردهة، شاشة اللعب، الإدخال
const $=id=>document.getElementById(id), esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const IC={gear:'M12 8.500a3.500 3.500 0 1 0 .01 0M12 2.500v3M12 18.500v3M2.500 12h3M18.500 12h3M5.300 5.300l2.100 2.100M16.600 16.600l2.100 2.100M18.700 5.300l-2.100 2.100M7.400 16.600l-2.100 2.100',knife:'M4 20l5-5M8 13l3 3M10 14L20 3c1 5-2 10-7 14z',fire:'M12 3v5M12 16v5M3 12h5M16 12h5M12 11v2',ads:'M12 5a7 7 0 1 0 0 14a7 7 0 1 0 0-14M12 2v6M12 16v6M2 12h6M16 12h6',jump:'M12 20V6M6 11l6-6l6 6M6 21h12',crouch:'M13 3a2 2 0 1 0 .01 0M12.5 8l-1 6h6v6M11.5 14l-5 1.500l1.500 4.500M12.500 9.500l4.500 2h3',prone:'M4.500 11a2 2 0 1 0 .01 0M7.500 14.500l6 1l7 .5M8 14.500l-1.500 3h-4M20.500 16v2.500M2 21h20',stand:'M12 2.500a2 2 0 1 0 .01 0M12 7v7M12 14l-3 7M12 14l3 7M12 9l5 2M12 9l-4 3',star:'M12 3l2.700 5.800l6.300.8l-4.600 4.300l1.200 6.300L12 17l-5.600 3.200l1.200-6.300L3 9.600l6.300-.8z',lock:'M6 11h12v9H6zM8.500 11V8a3.500 3.500 0 0 1 7 0v3',reload:'M19 8a8 8 0 1 0 1 6M20 3v6h-6',nade:'M12 8a6 6 0 1 0 0 12a6 6 0 1 0 0-12M10 8V4h5l3 3',swap:'M4 8h14l-4-4M20 16H6l4 4',pause:'M8 5v14M16 5v14',radar:'M12 12L18 6M4 12a8 8 0 0 1 8-8M12 20a8 8 0 0 0 8-8M8 12a4 4 0 0 1 4-4',strike:'M12 2v9M8 8l4 4l4-4M4 20l4-4M20 20l-4-4M12 21v-5',drone:'M9 10h6v4H9zM9 10L5 6M15 10l4-4M9 14l-4 4M15 14l4 4M2 6h6M16 6h6',pulse:'M2 12h5l3-7l4 14l3-7h5',shield:'M12 3l8 3v6c0 5-4 8-8 9c-4-1-8-4-8-9V6z',heal:'M12 5v14M5 12h14'};
const sil=n=>`<svg class="sil" viewBox="0 0 64 64" aria-hidden="true">${SIL[n]}</svg>`;
const ico=n=>`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${IC[n]||UIC[n]}"/></svg>`;
const mmss=t=>{t=Math.max(0,Math.ceil(t));return Math.floor(t/60)+':'+String(t%60).padStart(2,'0')};
const UI={tab:'camp',sel:S.gun,ci:0,
  show(...ids){for(const i of['lobby','hud','end','pause','ups'])$(i).hidden=!ids.includes(i)},
  frame(){const c=document.body.classList,r=document.documentElement.style;c.toggle('rot',!!G.rot);c.toggle('port',G.w<G.h);c.toggle('low',G.h<=480);c.toggle('tch',I.touch);r.setProperty('--W',G.w+'px');r.setProperty('--H',G.h+'px');this.span()},
  // عرض المساحة الحرة من المشهد بجانب القوائم
  span(){const p=$('panel');this.free=!$('lobby').hidden&&p.offsetLeft>60?p.offsetLeft:G.w*.5},
  // ——— الردهة ———
  lobby(){this.show('lobby');this.ci=C.next();this.head();this.go(this.tab);Snd.music(true)},
  head(){const lv=levelOf(S.xp),a=xpAt(lv),b=xpAt(lv+1);$('lv').textContent=lv;$('rk').textContent=rankOf(S.xp);$('nm').value=S.name;$('xpb').style.width=(S.xp-a)/(b-a)*100+'%';$('xpt').textContent=`${S.xp-a} / ${b-a} خبرة`},
  go(t){this.tab=t;document.querySelectorAll('#tabs button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===t));$('panel').innerHTML=this['p_'+t]();$('panel').scrollTop=0;$('start').hidden=t!=='play'&&t!=='camp';$('start').textContent=t==='camp'?(C.key().done[CAMP[this.ci].id]?'أعد المرحلة':'ابدأ المرحلة'):'ابدأ المباراة';this.span();if(t==='gun')G.showGun(this.sel)},
  // إعادة رسم الإعدادات حيث هي: في الردهة أو داخل المباراة
  reset(c){const p=!$('pause').hidden,b=$(p?'pset':'panel'),y=b.scrollTop;b.innerHTML=this.p_set();b.scrollTop=y;if(c){const f=[...b.querySelectorAll('[data-a=bind]')].find(q=>q.dataset.k===c.kind&&q.dataset.v===c.a);if(f)f.focus({preventScroll:true})}},
  note(t){const e=document.querySelector('.capn');if(e)e.textContent=t},
  diffs(){return `<div class="row"><h3>الصعوبة</h3><div class="seg">${DIFF.map((d,i)=>`<button data-a="diff" data-v="${i}" aria-pressed="${i===S.diff}">${d.n}</button>`).join('')}</div></div>`},
  stars(n){return `<span class="stars" role="img" aria-label="${n} من 3 نجوم">${[1,2,3].map(i=>`<svg viewBox="0 0 24 24" class="${i<=n?'on':''}"><path d="${IC.star}"/></svg>`).join('')}</span>`},
  p_camp(){const K=C.key().done,M=CAMP[this.ci],w=id=>WEAPONS[id].n;
    return `<div class="hero" style="background-image:linear-gradient(0deg,#0e1f23f2 6%,#0e1f2333 70%),url(assets/camp/${M.id}.jpg)"><h2>${M.n}</h2><p>${M.place}، ${M.time}</p></div>
    <p class="brief">${M.brief}</p><p class="note">العتاد: ${w(M.gun)} و${w(M.sec)}. الوقت المستهدف ${mmss(M.par)}.</p>
    <div class="row"><h3>المراحل<small>أُنجز ${Object.keys(K).length} من ${CAMP.length}</small></h3></div>
    <ol class="stages">${CAMP.map((m,i)=>{const d=K[m.id],o=C.open(i);return `<li><button data-a="stage" data-v="${i}" aria-pressed="${i===this.ci}" ${o?'':'disabled'}><em>${i+1}</em><b>${m.n}</b><span>${m.place}</span>${o?this.stars(d?d.s:0):`<svg viewBox="0 0 24 24" class="lk" aria-label="مغلقة"><path d="${IC.lock}"/></svg>`}</button></li>`}).join('')}</ol>${this.diffs()}`},
  p_play(){const M=MODES[S.mode],mp=S.map[S.mode]||M.maps[0];
    return `<div class="modes">${Object.entries(MODES).slice(1).map(([k,m])=>`<button class="mode" data-a="mode" data-v="${k}" aria-pressed="${k===S.mode}"><b>${m.n}</b><span>${m.d}</span></button>`).join('')}</div>
    <div class="row"><h3>الخريطة</h3><div class="seg">${M.maps.map(m=>`<button data-a="map" data-v="${m}" aria-pressed="${m===mp}">${MAPS[m]}</button>`).join('')}</div></div>
    ${this.diffs()}`},
  p_gun(){const id=this.sel,s=gunStats(id,attOf(id)),b=WEAPONS[id],at=attOf(id),k=S.gk[id]||0;
    const bar=(n,v,o)=>`<div class="stat"><span>${n}</span><i><u style="width:${clamp(v,4,100)}%"></u></i><em class="${v>o+.6?'up':v<o-.6?'dn':''}">${Math.round(clamp(v,4,100))}</em></div>`;
    const F={'الضرر':q=>Math.min(100,q.dmg*(q.pel||1)*.8),'سرعة الإطلاق':q=>q.rpm/9.2,'المدى':q=>Math.min(100,q.rng*1.15+15),'الثبات':q=>100-q.rec*1700,'الحركة':q=>(q.mv-.7)*230,'سرعة التصويب':q=>100-q.adsT*170};
    return `${[['السلاح الأساسي',PRIMARY],['السلاح الثانوي',SECONDARY]].map(([n,l])=>`<div class="row"><h3>${n}</h3></div><div class="scroll guns">${l.map(g=>`<button data-a="gun" data-v="${g}" aria-pressed="${g===id}"><b>${WEAPONS[g].n}</b><span>${g===S.gun||g===S.sec?'مجهّز':WEAPONS[g].t}</span></button>`).join('')}</div>`).join('')}
    <div class="stats">${Object.entries(F).map(([n,f])=>bar(n,f(s),f(b))).join('')}</div>
    ${Object.entries(ATTACH).filter(([k])=>!(id==='mada'&&k==='sight')).map(([k,a])=>`<div class="row"><h3>${a.n}<small>${a.o[at[k]].d}</small></h3><div class="seg">${Object.entries(a.o).map(([o,v])=>`<button data-a="att" data-k="${k}" data-v="${o}" aria-pressed="${at[k]===o}">${v.n}</button>`).join('')}</div></div>`).join('')}
    <div class="row"><h3>الطلاء<small>إقصاءات هذا السلاح: ${k}</small></h3><div class="camos">${CAMOS.map((c,i)=>`<button data-a="camo" data-v="${i}" aria-pressed="${(S.camo[id]||0)===i}" ${k<c.k?'disabled':''}><i style="background:#${c.c.toString(16).padStart(6,'0')}"></i>${c.n}${k<c.k?`<small>${c.k} إقصاء</small>`:''}</button>`).join('')}</div></div>`},
  p_op(){const lv=levelOf(S.xp);return `<div class="modes">${OPERATORS.map(o=>`<button class="mode" data-a="op" data-v="${o.id}" aria-pressed="${o.id===S.op}" ${lv<o.lv?'disabled':''}><b>${o.n}</b><span>${lv<o.lv?'يُفتح عند المستوى '+o.lv:o.b}</span></button>`).join('')}</div>
    <div class="row"><h3>المهارة الخاصة</h3></div><div class="modes">${Object.entries(SKILLS).map(([k,s])=>`<button class="mode sk" data-a="skill" data-v="${k}" aria-pressed="${k===S.skill}">${ico(k)}<b>${s.n}</b><span>${s.d}، كل ${s.cd} ثانية</span></button>`).join('')}</div>`},
  p_quest(){const s=S.st;return `<h2>مهام اليوم</h2>${dailyMissions().map(m=>{const p=Math.min(m.g,S.prog[m.id]||0);return `<div class="quest ${S.done[m.id]?'ok':''}"><b>${m.n}</b><em>${S.done[m.id]?'اكتملت':p+' / '+m.g}</em><i><u style="width:${p/m.g*100}%"></u></i></div>`}).join('')}<p class="note">كل مهمة تمنح 400 نقطة خبرة، وتُحتسب في نهاية المباراة.</p>
    <h2>سجلّك</h2><div class="nums">${[['مباريات',s.m],['انتصارات',s.w],['إقصاءات',s.k],['نسبة الإقصاء',(s.k/Math.max(1,s.d)).toFixed(2)]].map(x=>`<div><b>${x[1]}</b><span>${x[0]}</span></div>`).join('')}</div>`},
  // شكل كل خيار؛ واسم الخيار الحالي يظهر بجوار العنوان
  SI:{q:['q1','q2','q3'],sh:['sh0','sh1','sh2'],rf:['off','drop'],mb:['off','blur'],tod:['map','dawn','noon','dusk','moon','cycle'],rain:['off','rain1','rain2'],dyn:['off','on'],showF:['eyeoff','eye'],music:['off','note'],tAds:['hold','cycle'],tCr:['hold','cycle'],adsTog:['hold','cycle'],crTog:['hold','cycle'],runTog:['hold','cycle'],tRun:['push','touch'],auto:['off','on'],invY:['off','flipy'],padInv:['off','flipy'],stickFix:['move','lock']},
  XI:{btn:'touch',tog:'flipx',sens:'eye',gfx:'pic',fps:'gauge',snd:'vol'},
  AI:{fwd:'up',back:'down',left:'left',right:'right',melee:'knife',w1:'@swap',w2:'@swap',take:'on',skill:'star',st0:'radar',st1:'strike',st2:'drone',score:'clock',pause:'pause'},
  // أيقونة فعل أو زر: ظل جندي إن وُجد، وإلا خط بسيط
  act1(a){const n=(this.AI[a]||a).replace('@','');return SIL[n]?sil(n):ico(n)},
  sec:'btn',val(k){const v=S.set[k];return k==='fov'?v+'°':k==='res'||k==='vol'?Math.round(v*100)+'٪':v.toFixed(2)},
  p_set(){
    const s=S.set,T=I.touch,r=(k,n,a,b,st)=>`<label class="rng" for="s-${k}"><span>${n}</span><input id="s-${k}" type="range" min="${a}" max="${b}" step="${st}" value="${s[k]}" data-s="${k}"><output>${this.val(k)}</output></label>`,
      g=(k,n,o,d='',vs)=>`<div class="row"><h3><span>${n}${d?`<i>${d}</i>`:''}</span><small class="now">${o[Math.max(0,(vs||o.map((_,i)=>i)).indexOf(s[k]||0))]}</small></h3><div class="seg">${o.map((x,i)=>{const v=vs?vs[i]:i,c=this.SI[k];return `<button data-a="set" data-k="${k}" data-v="${v}" aria-pressed="${(s[k]||0)===v}" aria-label="${n}: ${x}" title="${x}">${c&&c[i]?ico(c[i]):x==='بلا حد'?'∞':x}</button>`}).join('')}</div></div>`,
      bind=(kind,L)=>{const c=Ctl.cap;return `<p class="note capn" role="status">${c?(kind==='pad'?'اضغط زر الذراع الجديد، أو Esc للإلغاء':'اضغط المفتاح أو زر الفأرة الجديد، أو Esc للإلغاء'):'اختر أمرًا ثم اضغط زره الجديد'}</p><div class="binds">${L.map(([a,n])=>{const on=c&&c.kind===kind&&c.a===a;return `<button data-a="bind" data-k="${kind}" data-v="${a}" class="${on?'cap':''}"><span>${this.act1(a)}${n}</span><b>${on?'اضغط الآن':kind==='pad'?Ctl.PN[Ctl.btn(a)]||'بلا':Ctl.name(Ctl.key(a))}</b></button>`}).join('')}</div><button class="alt ib" data-a="dflt" data-v="${kind}">${ico('undo')}<span>استعادة الأزرار الأصلية</span></button>`};
    const H=['ضغط مستمر','تبديل بضغطة'],L=['لا','نعم'],D=this.dev||(this.dev=T?'touch':'key'),X={btn:'الأزرار',tog:'خيارات التبديل',sens:'الحساسية',gfx:'الرسوم',fps:'الإطارات',snd:'الصوت'},
      DV={touch:()=>`${$('pause').hidden?`<button class="alt mv ib" data-a="edit">${ico('move')}<span>تغيير أماكن الأزرار</span></button>`:''}<p class="note">اسحب أي زر إلى أي مكان، وغيّر حجمه ووضوحه أو أزِله. لديك ترتيبات جاهزة وثلاثة أماكن لحفظ ترتيبك.</p><div class="row"><h3><span>الترتيب المستخدم</span><small class="now">ترتيبي ${(S.li||0)+1}</small></h3><div class="seg">${[0,1,2].map(i=>`<button data-a="lay" data-v="${i}" aria-pressed="${i===(S.li||0)}" aria-label="ترتيبي ${i+1}">${i+1}</button>`).join('')}</div></div>${g('stickFix','مقبض الحركة',['يتبع إصبعك','ثابت في مكانه'])}`,key:()=>bind('key',ACT),pad:()=>bind('pad',ACT.filter(a=>a[3]!==undefined))},P={
      btn:()=>`<div class="seg">${[...(T?[['touch','أزرار اللمس']]:[]),['key','لوحة المفاتيح والفأرة'],['pad','ذراع التحكم']].map(([k,n])=>`<button data-a="dev" data-v="${k}" aria-pressed="${k===D}" aria-label="${n}" title="${n}">${ico({touch:'touch',key:'keyb',pad:'padc'}[k])}</button>`).join('')}</div><p class="now dvn">${{touch:'أزرار اللمس',key:'لوحة المفاتيح والفأرة',pad:'ذراع التحكم'}[D]}</p>${DV[D]()}`,
      tog:()=>T?`${g('tAds','زر التصويب',H)}${g('tCr','زر نصف الجلسة',H)}${g('tRun','الركض',['ادفع المقبض لآخره','يستمر حتى ترفع إصبعك'])}${g('auto','إطلاق تلقائي عند التصويب على خصم',['متوقف','مفعّل'])}${g('adsTog','التصويب بذراع التحكم',H)}`:`${g('adsTog','التصويب',H)}${g('crTog','نصف الجلسة',H)}${g('runTog','الركض',H)}`,
      sens:()=>`${r('sens','حساسية النظر',.3,2.5,.05)}${r('adsSens','حساسية التصويب',.3,1.5,.05)}${g('invY',T?'عكس النظر عموديًا باللمس':'عكس النظر عموديًا بالفأرة',L)}${g('padInv','عكس النظر عموديًا بالذراع',L)}`,
      gfx:()=>`${g('q','الجودة العامة',['خفيفة','متوازنة','عالية'],'تضبط الخيارات أدناه')}${g('sh','الظلال',['متوقفة','خفيفة','كاملة'])}${s.q?g('rf','انعكاس الأرض المبتلة',['متوقف','مفعّل'])+g('mb','ضبابية الحركة',['متوقفة','مفعّلة']):''}${g('tod','وقت اليوم',['حسب الخريطة','فجر','ظهر','غروب','ليل','يتغيّر'],'للمباريات الحرة، من المباراة القادمة')}${g('rain','المطر',['متوقف','خفيف','كامل'])}${r('fov','مجال الرؤية',60,95,1)}`,
      fps:()=>`${g('fps','حدّ الإطارات في الثانية',['30','60','90','120','بلا حد'],'لا يتجاوز تردد شاشتك',[30,60,90,120,0])}${g('dyn','ضبط تلقائي للسلاسة',['متوقف','مفعّل'],'يخفّض الدقة والتأثيرات عند البطء')}${r('res','دقة العرض',.5,1,.05)}${g('showF','عداد الإطارات أثناء اللعب',['مخفي','ظاهر'])}`,
      snd:()=>r('vol','مستوى الصوت',0,1,.05)+g('music','موسيقى الردهة',['متوقفة','مفعّلة'])};
    return `<div class="secs">${Object.entries(X).map(([k,n])=>`<button data-a="sec" data-v="${k}" aria-pressed="${k===this.sec}" aria-label="${n}" title="${n}">${ico(this.XI[k])}<span>${n}</span></button>`).join('')}</div>${P[this.sec]()}`},
  act(b){const {a,v,k}=b.dataset;Snd.init();Snd.ui();
    if(a==='stage')this.ci=+v;if(a==='mode')S.mode=v;if(a==='map')S.map[S.mode]=v;if(a==='diff')S.diff=+v;if(a==='gun'){this.sel=v;SECONDARY.includes(v)?S.sec=v:S.gun=v}if(a==='att'){S.att[this.sel]=attOf(this.sel);S.att[this.sel][k]=v}if(a==='camo')S.camo[this.sel]=+v;if(a==='op')S.op=v;if(a==='skill')S.skill=v;
    if(a==='set'){S.set[k]=+v;Perf.apply(k);if(k==='music'&&G.state==='lobby')Snd.music(+v)}
    if(a==='sec')this.sec=v;if(a==='dev')this.dev=v;if(a==='lay')Ctl.slot(+v);if(a==='bind'){Ctl.start(k,v);return}if(a==='dflt'){if(v==='pad')S.pad={};else S.keys={}}if(a==='edit'){Ctl.edit(!$('pause').hidden?'pause':'lobby');return} save();
    if(['sec','dev','set','dflt','lay'].includes(a)){const p=!$('pause').hidden,B=$(p?'pset':'panel');this.reset();if(a==='sec')B.scrollTop=0;const f=[...B.querySelectorAll('button')].find(q=>q.dataset.a===a&&q.dataset.v===v&&q.dataset.k===k);if(f)f.focus({preventScroll:true});return} const y=$('panel').scrollTop,gx=[...document.querySelectorAll('.guns')].map(g=>g.scrollLeft);this.go(this.tab);$('panel').scrollTop=y;document.querySelectorAll('.guns').forEach((g,i)=>g.scrollLeft=gx[i]||0);if(['op','gun','att','camo'].includes(a))G.showOp();
    const f=[...$('panel').querySelectorAll('button')].find(q=>q.dataset.a===a&&q.dataset.v===v&&q.dataset.k===k);if(f)f.focus({preventScroll:true})},
  // ——— اللعب ———
  play(){this.show('hud');$('hud').className='m-'+G.mode+(I.touch?' touch':'');for(const i of['feed','medals'])$(i).innerHTML='';$('dead').hidden=true;$('scope').hidden=true;$('board').hidden=true;this.pq=0;this.prompt(null);for(const i of['arcs','wms','ngs'])$(i).innerHTML='';for(const i of['obj','eye','sub','intro','lost'])$(i).hidden=true;$('hint').classList.remove('a');
    $('bSkill').innerHTML=ico(S.skill)+'<u></u><kbd data-key="skill"></kbd>';document.querySelectorAll('[data-key]').forEach(e=>e.textContent=Ctl.name(Ctl.key(e.dataset.key)));$('fps').hidden=!S.set.showF;$('fps').textContent='';Ctl.runT=false;$('pts').innerHTML=G.pts.map(p=>`<b>${p.n}</b>`).join('');this.gun();if(!I.touch)lock()},
  gun(){const m=G.me;if(!m||!m.gun)return;const g=m.gun;$('gn').textContent=G.glide?'هبوط':g.st.n;$('am').textContent=G.glide?'–':g.ammo;$('rs').textContent=G.glide?'':g.res;$('am').className=g.ammo<=g.st.mag*.25?'low':'';$('nd').textContent=m.nades;this.sg=-1;STREAKS.forEach((s,i)=>$('st'+i).classList.toggle('on',!!m.have[i]))},
  feed(by,t,w,head){const c=a=>a.me?'me':a.team===0&&G.me.team===0?'al':'en',d=document.createElement('div');d.innerHTML=`${by?`<b class="${c(by)}">${esc(by.name)}</b>`:''}<i>${esc(w||'خارج المعركة')}${head?' · رأس':''}</i><b class="${c(t)}">${esc(t.name)}</b>`;$('feed').prepend(d);while($('feed').children.length>4)$('feed').lastChild.remove();setTimeout(()=>d.remove(),5000)},
  medal(n,p){const d=document.createElement('div');d.innerHTML=`<b>${n}</b><span>+${p}</span>`;$('medals').append(d);while($('medals').children.length>3)$('medals').firstChild.remove();setTimeout(()=>d.remove(),1900)},
  points(n){const e=$('ptn');e.textContent='+'+n;e.classList.remove('a');void e.offsetWidth;e.classList.add('a')},
  hit(h,k){const e=$('hm');e.className='';void e.offsetWidth;e.className='a'+(k?' k':h?' h':'')},
  hurt(by){const d=document.createElement('i');d.by=by.pos.clone();d.t=G.time;$('arcs').append(d);while($('arcs').children.length>4)$('arcs').firstChild.remove()},
  toast(t){const e=$('toast');e.textContent=t;e.classList.remove('a');void e.offsetWidth;e.classList.add('a')},
  scope(on){$('scope').hidden=!on}, prompt(t){if(t===this.pq)return;this.pq=t;$('take').hidden=!t;if(t)$('take').firstElementChild.textContent=t},
  respawn(by){const e=$('dead');e.hidden=!(G.me&&!G.me.alive);if(!e.hidden){$('dby').textContent=by?'أقصاك '+by.name:'خرجت من المعركة'}},
  board(){const br=G.mode==='br',r=G.actors.slice().sort((a,b)=>b.score-a.score||b.k-a.k).slice(0,12);return `<table><thead><tr><th>المقاتل</th><th>إقصاء</th><th>سقوط</th><th>النقاط</th></tr></thead><tbody>${r.map(a=>`<tr class="${a.me?'me':a.team===0?'al':'en'}"><td>${esc(a.name)}</td><td>${a.k}</td><td>${a.d}</td><td>${a.score}</td></tr>`).join('')}</tbody></table>`},
  // ——— واجهة الحملة ———
  intro(M){const e=$('intro'),[h,a,b]=e.firstElementChild.children;h.textContent=M.n;a.textContent=M.place;b.textContent=M.time;e.hidden=true;void e.offsetWidth;e.hidden=false;setTimeout(()=>e.hidden=true,5200)},
  obj(t){const e=$('obj');e.hidden=!t;if(t){e.firstElementChild.textContent=t;e.classList.remove('a');void e.offsetWidth;e.classList.add('a')}},
  sub(l){const e=$('sub');e.hidden=!l;if(l){e.children[0].textContent=l[0];e.children[1].textContent=l[1]}},
  hint(t){const e=$('hint');e.textContent=t;e.classList.remove('a');void e.offsetWidth;e.classList.add('a')},
  lost(w){const e=$('lost');e.hidden=w===null&&!C.over;if(!e.hidden)e.firstElementChild.textContent=w||'سقطت في المعركة'},
  debrief(o){this.show('end');const M=C.m,m=G.me,last=C.mi===CAMP.length-1,l1=levelOf(S.xp);$('end').className='win camp';$('et').textContent=last?'انتهت الحملة':'اكتملت المرحلة';
    $('es').innerHTML=last?'غرقت سفينة «الفنار» مع آخر آلاتها، وعاد الصيادون إلى المرفأ مع أول الضوء. شكرًا لك، من نوف وياسر وسمر.':M.n;
    $('en').innerHTML=[['الوقت',mmss(o.t)],['إقصاء',m.k],['الدقة',Math.round(o.acc*100)+'%'],['سقوط',C.deaths]].map(x=>`<div><b>${x[1]}</b><span>${x[0]}</span></div>`).join('');
    const why=(ok,t)=>`<span class="dn ${ok?'':'no'}">${t}</span>`;$('ex').innerHTML=`${this.stars(o.star)}<span>+${o.xp} خبرة، المستوى ${l1}</span>${why(o.t<=M.par,'الوقت المستهدف: '+mmss(M.par))}${why(C.deaths<=1,'سقوط مرة واحدة على الأكثر')}`;$('eb').innerHTML='';$('again').textContent=last?'أعد المرحلة':'المرحلة التالية: '+CAMP[C.mi+1].n;this.nx=['camp',last?C.mi:C.mi+1]},
  // إسقاط نقطة من العالم على الشاشة، مع إبقائها داخل الإطار
  proj(x,y,z){const v=V3(x,y,z).project(G.cam),b=v.z>1;let X=(v.x*.5+.5)*G.w,Y=(-v.y*.5+.5)*G.h;if(b){X=G.w-X;Y=G.h*.8}const px=46,py=I.touch?74:84,o=b||X<px||X>G.w-px||Y<py||Y>G.h-py;if(b)X=X<G.w/2?px:G.w-px;return[clamp(X,px,G.w-px),clamp(Y,py,G.h-py),o]},
  chud(){
    const m=G.me,s=C.s,cv=$('comp'),x=cv.getContext('2d'),n=cv.width,h=cv.height,g=C.over?null:C.goal(),yaw=-G.look.yaw,k=n/2.6;if(!s)return;x.clearRect(0,0,n,h);x.textAlign='center';x.textBaseline='alphabetic';
    for(let i=0;i<24;i++){const d=angDiff(i*Math.PI/12,yaw);if(Math.abs(d)>1.25)continue;const X=n/2+d*k;x.globalAlpha=1-Math.abs(d)/1.3;x.fillStyle='#f3e4c6';if(i%6===0){x.font='700 32px Changa,sans-serif';x.fillText('شقجغ'[i/6],X,42)}else x.fillRect(X-1.5,i%3?26:18,3,i%3?12:22)}
    x.globalAlpha=1;x.fillStyle='#fff';x.fillRect(n/2-1.5,0,3,12);if(g){const d=clamp(angDiff(Math.atan2(g.x-m.pos.x,-(g.z-m.pos.z)),yaw),-1.22,1.22),X=n/2+d*k;x.fillStyle='#ffc94a';x.beginPath();x.moveTo(X,70);x.lineTo(X-11,52);x.lineTo(X+11,52);x.fill()}
    // علامات الأهداف
    const L=[];if(!C.over){const near=C.few&&['clear','boss'].includes(s.k)?C.foes().slice(0,3).map(a=>[a.pos.x,a.pos.y+1.9*(a.scale||1),a.pos.z]):null;if(near&&near.length)L.push(...near);else if(C.tg.length)for(const t of C.tg)t.hp>0&&L.push([t.x,2.1,t.z]);else if(s.p&&s.k!=='live')L.push([C.at.x,1.7,C.at.z])}
    const w=$('wms');while(w.children.length<L.length)w.insertAdjacentHTML('beforeend','<div><i></i><span></span></div>');while(w.children.length>L.length)w.lastChild.remove();
    L.forEach((p,i)=>{const e=w.children[i],[X,Y,o]=this.proj(...p);e.style.transform=`translate(${X.toFixed(1)}px,${Y.toFixed(1)}px)`;e.className=o?'off':'';e.lastChild.textContent=Math.round(Math.hypot(p[0]-m.pos.x,p[2]-m.pos.z))+' م'});
    // تقدّم الهدف وعدّاده
    let q=-1,t='';if(s.k==='use'&&C.u>0)q=C.u/s.dur;if(s.k==='hold'){q=C.hd/s.sec;t=Math.hypot(m.pos.x-C.at.x,m.pos.z-C.at.z)<s.r?'':'عُد إلى الموقع'}if(s.k==='live'){q=C.t/s.sec;t=mmss(s.sec-C.t)}if(s.limit)t=mmss(s.limit-C.t);
    const O=$('obj');O.children[1].style.visibility=q>=0?'':'hidden';O.children[1].firstElementChild.style.width=clamp(q,0,1)*100+'%';O.children[2].textContent=t;O.children[2].className=s.limit&&s.limit-C.t<15?'hot':'';
    const eye=C.m.quiet&&!C.alarm&&G.actors.reduce((v,a)=>Math.max(v,a.alive&&a.sus||0),0);$('eye').hidden=!(eye>.05);if(eye)$('eye').firstElementChild.firstElementChild.style.width=Math.min(1,eye)*100+'%';
  },
  // قنبلة قريبة: سهم يشير إليها
  ngs(){const m=G.me,L=m.alive?G.nades.filter(n=>n.by!==m&&n.m.position.distanceTo(m.pos)<7.5):[],w=$('ngs');while(w.children.length<L.length)w.insertAdjacentHTML('beforeend',`<div>${ico('nade')}</div>`);while(w.children.length>L.length)w.lastChild.remove();L.forEach((n,i)=>{const p=n.m.position,a=-angDiff(Math.atan2(-(p.x-m.pos.x),-(p.z-m.pos.z)),G.look.yaw);w.children[i].style.transform=`translate(${Math.sin(a)*110}px,${-Math.cos(a)*110}px)`})},
  hud(dt){
    const m=G.me;if(!m)return;const hp=Math.ceil(m.hp);if(this.hv!==hp){this.hv=hp;$('hpv').textContent=hp}$('hpb').style.width=m.hp/m.max*100+'%';$('hpb').className=hp<35?'low':'';$('arb').style.width=Math.min(100,m.shield||m.armor)+'%';
    $('vig').style.opacity=m.alive?clamp(1-m.hp/m.max*1.35,0,.85)+(m.out?.35:0):.8;
    const s=m.gun.st,k=m.adsP||0,sp=lerp(s.hip*(1+Math.min(1,(m.spd||0)/6)*.7)*(1+(m.bloom||0)),s.ads,k)*(m.prone?.6:m.crouch?.8:1),gap=Math.max(3,sp/(G.cam.fov*Math.PI/180)*G.h*.72);$('xh').style.setProperty('--g',gap.toFixed(1)+'px');$('xh').style.opacity=!m.alive||G.glide||k>.6&&!s.pel?0:1;$('xh').classList.toggle('foe',!!G.aim&&Math.hypot(G.aim.yy,G.aim.pp)<.05);
    const sk=$('bSkill');sk.classList.toggle('on',!(m.skT>0));sk.querySelector('u').style.height=(m.skT>0?m.skT/m.skM*100:0)+'%';$('rl').hidden=!(m.rel>0);if(m.rel>0)$('rl').firstElementChild.style.width=(1-m.rel/m.relT)*100+'%';
    if(!m.alive)$('dtm').textContent=['tdm','dom','ffa'].includes(G.mode)?'العودة خلال '+Math.max(1,Math.ceil(m.resp-G.time)):'';
    for(const d of[...$('arcs').children]){const a=G.time-d.t;if(a>1.3){d.remove();continue}const w=Math.atan2(-(d.by.x-m.pos.x),-(d.by.z-m.pos.z));d.style.transform=`rotate(${-angDiff(w,G.look.yaw)}rad)`;d.style.opacity=1-a/1.3}
    this.ngs();const st=m.prone?2:m.crouch?1:0;if(st!==this.sg){this.sg=st;$('gx').innerHTML=ico(['stand','crouch','prone'][st])+`<span>${ico('nade')}${m.nades}</span>`;$('bCr').classList.toggle('on',st===1);$('bPr').classList.toggle('on',st===2)}
    if(G.mode==='camp'){if(!I.touch||(this.ct=(this.ct||0)+dt)>.03){this.ct=0;this.chud()}return}
    if((this.ht=(this.ht||0)+dt)<.05)return;this.ht=0;let l='',c='',r='';const M=G.mode;
    if(M==='tdm'||M==='dom'){l=Math.floor(G.sc[0]);r=Math.floor(G.sc[1]);c=mmss(G.limit)}
    if(M==='ffa'){const t=Math.max(...G.actors.filter(a=>!a.me).map(a=>a.k));l=m.k;r=t;c=mmss(G.limit)}
    if(M==='siege'){l='موجة '+G.wave;r=(G.toSpawn+G.actors.filter(a=>!a.me&&a.alive).length)+' باقٍ';c=m.score}
    if(M==='br'){const z=G.zone;l=G.actors.filter(a=>a.alive).length+' أحياء';r=m.k+' إقصاء';c=z.wait>0?mmss(z.wait):'انكماش'}
    $('sl').textContent=l;$('sr').textContent=r;$('sc').textContent=c;
    if(M==='dom')[...$('pts').children].forEach((e,i)=>{const p=G.pts[i];e.className=p.own===0?'al':p.own===1?'en':'';e.style.setProperty('--p',Math.abs(p.pr)*100+'%');e.classList.toggle('here',!!p.mine)});
    this.map();
  },
  map(){
    const cv=$('mm'),x=cv.getContext('2d'),n=cv.width,W=G.map,m=G.me,z=G.mode==='br'?1.7:4.6,s=W.mapS;x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,n,n);x.save();x.beginPath();x.arc(n/2,n/2,n/2-2,0,7);x.clip();x.fillStyle='rgba(18,38,42,.62)';x.fillRect(0,0,n,n);
    x.translate(n/2,n/2);x.rotate(G.look.yaw);x.scale(z,z);x.translate(-m.pos.x,-m.pos.z);W.drawMap(x,m.pos.x,m.pos.z,n/2/z,G.time);
    if(G.zone){const q=G.zone;x.lineWidth=2;x.strokeStyle='#ff6a45';x.beginPath();x.arc(q.x,q.z,q.r,0,7);x.stroke();x.lineWidth=1;x.strokeStyle='#fff';x.beginPath();x.arc(q.tx,q.tz,q.tr,0,7);x.stroke();for(const l of G.loot)if(l.k==='gun'){x.fillStyle='rgba(243,228,198,.8)';x.fillRect(l.x-.6,l.z-.6,1.2,1.2)}}
    const R=(n/2-9)/z,dot=(X,Z,c,r,edge)=>{let dx=X-m.pos.x,dz=Z-m.pos.z,d=Math.hypot(dx,dz);if(d>R){if(!edge)return;dx*=R/d;dz*=R/d}x.fillStyle=c;x.beginPath();x.arc(m.pos.x+dx,m.pos.z+dz,r/z,0,7);x.fill()};
    for(const p of G.pts){let dx=p.x-m.pos.x,dz=p.z-m.pos.z,d=Math.hypot(dx,dz);if(d>R){dx*=R/d;dz*=R/d}x.save();x.translate(m.pos.x+dx,m.pos.z+dz);x.rotate(-G.look.yaw);x.fillStyle=['#f3e4c6','#6fd0d8','#ff6a45'][p.own+1];x.font=`700 ${19/z}px Changa,sans-serif`;x.textAlign='center';x.textBaseline='middle';x.fillText(p.n,0,0);x.restore()}
    for(const a of G.actors)if(a.alive&&!a.me){if(!enemyOf(a,m))dot(a.pos.x,a.pos.z,'#6fd0d8',4.5);else if(G.time<G.radar||G.time<G.pulse||G.time-a.seen<1.2||a.look.bot)dot(a.pos.x,a.pos.z,'#ff5a3c',5,G.time<G.radar||a.look.bot)}
    x.restore();x.fillStyle='#fff';x.beginPath();x.moveTo(n/2,n/2-9);x.lineTo(n/2+6,n/2+7);x.lineTo(n/2,n/2+3);x.lineTo(n/2-6,n/2+7);x.fill();
  },
  upgrades(){G.paused=true;I.hold=true;if(document.exitPointerLock)document.exitPointerLock();const o=UPS.slice().sort(()=>Math.random()-.5).slice(0,3);this.uo=o;$('upl').innerHTML=o.map((u,i)=>`<button class="mode" data-u="${i}"><b>${u.n}</b><span>${u.d}</span></button>`).join('');$('upt').textContent='صمدت أمام الموجة '+G.wave;$('ups').hidden=false},
  upick(i){if($('ups').hidden||!this.uo[i])return;this.uo[i].f(G.me);$('ups').hidden=true;G.paused=false;Snd.medal(2);nextWave();if(!I.touch)lock()},
  pause(on){if(G.state!=='play'||!$('ups').hidden)return;G.paused=on;$('pause').hidden=!on;$('pobj').textContent=G.mode==='camp'&&C.s?'الهدف: '+C.s.t:'';release();Ctl.cap=null;if(on){if(document.exitPointerLock)document.exitPointerLock();$('pset').innerHTML=this.p_set()}else{document.querySelectorAll('[data-key]').forEach(e=>e.textContent=Ctl.name(Ctl.key(e.dataset.key)))}if(!on&&!I.touch)lock()},
  end(o){setTimeout(()=>{this.show('end');$('again').textContent='مباراة أخرى';this.nx=[S.mode];const m=G.me,M=G.mode;$('et').textContent=M==='siege'?`صمدت حتى الموجة ${G.wave}`:M==='br'?(o.place===1?'أنت الناجي الأخير':`المركز ${o.place} من 25`):o.win?'انتصار':'هزيمة';$('end').className=o.win?'win':'';
    const f=M==='tdm'||M==='dom'?`${Math.floor(G.sc[0])} مقابل ${Math.floor(G.sc[1])}`:MODES[M].n;$('es').textContent=f;$('en').innerHTML=[['إقصاء',m.k],['سقوط',m.d],['إصابات رأس',m.heads||0],['الضرر',Math.round(m.dealt||0)]].map(x=>`<div><b>${x[1]}</b><span>${x[0]}</span></div>`).join('');
    const l0=levelOf(o.old),l1=levelOf(S.xp);$('ex').innerHTML=`<b>+${o.xp} خبرة</b><span>${l1>l0?`ارتقيت إلى المستوى ${l1}`:`المستوى ${l1}، ${rankOf(S.xp)}`}</span><i><u style="width:${(S.xp-xpAt(l1))/(xpAt(l1+1)-xpAt(l1))*100}%"></u></i>${o.done.map(d=>`<span class="dn">مهمة مكتملة: ${d}</span>`).join('')}`;$('eb').innerHTML=M==='br'||M==='siege'?'':this.board()},Feel.slow>0?1700:900)}
};
// ——— الإدخال ———
function lock(){const c=$('gl');try{const p=c.requestPointerLock&&c.requestPointerLock();if(p&&p.catch)p.catch(()=>{})}catch(e){}}
function release(){I.lean=0;I.auto=false;for(const i of['bLnL','bLnR','bRun','bRun2'])$(i).classList.remove('on');I.fire=I.ads=I.jump=I.sprint=false;I.mx=I.my=0;I.keys={};stick=null;looks.clear();const n=$('nub');if(n)n.style.transform=''}
function pollKeys(){
  const k=I.keys,x=(Ctl.held('right')||k.ArrowRight?1:0)-(Ctl.held('left')||k.ArrowLeft?1:0),y=(Ctl.held('fwd')||k.ArrowUp?1:0)-(Ctl.held('back')||k.ArrowDown?1:0);if(y>0)Ctl.mv=true;else if(Ctl.mv)Ctl.mv=Ctl.runT=false;
  if(!stick){const l=Math.hypot(x,y)||1;I.mx=x/l;I.my=y/l;I.sprint=Ctl.held('run')||Ctl.runT;if(I.auto){I.my=1;I.sprint=true}} I.crouch=S.set.crTog&&Ctl.held('crouch')||!!I.cb; if(I.edge) I.lx-=I.edge*.03; Pad.move();
}
const lean=v=>{const m=G.me;if(!m||!m.alive||G.glide)return;I.lean=I.lean===v?0:v;$('bLnL').classList.toggle('on',I.lean<0);$('bLnR').classList.toggle('on',I.lean>0)};
const press={leanL:()=>lean(-1),leanR:()=>lean(1),run(){I.auto=!I.auto;for(const i of['bRun','bRun2'])$(i).classList.toggle('on',I.auto)},opts(){UI.pause(true)},reload:()=>reload(),nade(){const m=G.me;if(m.alive&&m.nades>0&&!G.glide&&!(G.time<m.nt)){m.nades--;m.nt=G.time+.6;m.swap=.3;throwNade(m,fwd(G.look.yaw,G.look.pitch));UI.gun()}},swap(){const m=G.me;if(m.alive&&!G.glide)setSlot(1-m.slot)},skill:()=>useSkill(),st0:()=>useStreak(0),st1:()=>useStreak(1),st2:()=>useStreak(2),take:()=>G.mode==='camp'?C.take():takeLoot(),melee:()=>melee(),prone(){I.proneTap=true},jump(){I.jump=true},crouch(){I.crouchTap=true;I.cb=true},pause:()=>UI.pause(true),ads(){I.ads=!I.ads;$('bAds').classList.toggle('on',I.ads)},score(){$('board').hidden=!$('board').hidden;if(!$('board').hidden)$('board').innerHTML=UI.board()}};
let stick=null; const looks=new Map();
// إحداثيات المؤشر في إطار اللعبة، ولو كانت مدارة على هاتف قائم
const pt=e=>G.rot?{x:e.clientY,y:innerWidth-e.clientX}:{x:e.clientX,y:e.clientY};
function wide(){const d=document.documentElement;if(!I.touch||!d.requestFullscreen||document.fullscreenElement)return;const p=d.requestFullscreen();if(p&&p.then)p.then(()=>{const o=screen.orientation;if(o&&o.lock)return o.lock('landscape')}).catch(()=>{})}
function bindInput(){
  const playing=()=>G.state==='play'&&!G.paused, h=$('hud');Ctl.init();
  addEventListener('keydown',e=>{
    if(e.target.matches&&e.target.matches('input[type=text]'))return; if(!$('ups').hidden&&/^Digit[123]$/.test(e.code)){UI.upick(+e.code[5]-1);return}
    if(!playing()&&/^Arrow/.test(e.code)&&!(e.target.type==='range'&&/Left|Right/.test(e.code))){e.preventDefault();Pad.nav((e.code==='ArrowRight')-(e.code==='ArrowLeft'),(e.code==='ArrowDown')-(e.code==='ArrowUp'));return}
    if(Ctl.ed){if(e.code==='Escape')Ctl.close(false);return}if(e.code===Ctl.key('pause')||e.code==='Escape'){if(G.state==='play'&&!e.repeat)UI.pause(!G.paused);return} if(!playing())return; if(['Space','Tab','ArrowUp','ArrowDown'].includes(e.code))e.preventDefault(); if(e.repeat)return;Ctl.down(e.code)});
  addEventListener('keyup',e=>Ctl.up(e.code));
  addEventListener('wheel',e=>{if(!playing())return;const c=e.deltaY<0?'WheelUp':'WheelDown';Ctl.down(c);Ctl.up(c)},{passive:true});
  // أحداث الفأرة لا المؤشر: الزر الثاني أثناء ضغط الأول لا يطلق pointerdown
  addEventListener('mousedown',e=>{if(!playing()||I.touch)return;const b=e.target.closest('[data-b]');if(b){press[b.dataset.b]&&press[b.dataset.b]();return}if(e.button===1||e.button>2)e.preventDefault();if(!I.locked)lock();Ctl.down('Mouse'+e.button)});
  addEventListener('mouseup',e=>{if(I.touch)return;if(e.button>2)e.preventDefault();Ctl.up('Mouse'+e.button)});
  addEventListener('blur',()=>{if(playing())UI.pause(true)}); document.addEventListener('visibilitychange',()=>{if(document.hidden&&playing())UI.pause(true)});
  document.addEventListener('pointerlockchange',()=>{const l=document.pointerLockElement===$('gl');if(I.locked&&!l&&playing()&&!I.hold)UI.pause(true);I.locked=l;I.hold=false;I.edge=0});
  addEventListener('mousemove',e=>{if(!playing()||I.touch)return;const k=.0022*(e.movementX||0);if(Math.abs(e.movementX)<400){I.lx-=k;I.ly-=.0022*(e.movementY||0)*(S.set.invY?-1:1)} I.edge=I.locked?0:e.clientX<24?-1:e.clientX>innerWidth-24?1:0});
  addEventListener('contextmenu',e=>{if(G.state==='play')e.preventDefault()});
  addEventListener('pointerdown',e=>{ // على النافذة: عند قفل المؤشر تصل الأحداث إلى اللوحة لا إلى الواجهة
    if(!playing())return; if(e.pointerType==='touch'&&!I.touch){I.touch=true;h.classList.add('touch');document.body.classList.add('tch')} const b=e.target.closest('[data-b]');
    if(e.pointerType==='mouse'&&!I.touch)return;
    e.preventDefault();try{h.setPointerCapture(e.pointerId)}catch(_){}
    if(b){const n=b.dataset.b;b.classList.add('dn');if(n==='fire'){I.fire=true}else if(n==='crouch'&&!S.set.tCr){if(G.me&&!G.me.crouch)I.crouchTap=true}else press[n]&&press[n]();looks.set(e.pointerId,{...pt(e),b,n})}
    else if(!stick&&(S.set.stickFix?Math.hypot(pt(e).x-Ctl.home().x,pt(e).y-Ctl.home().y)<100:Ctl.right()?pt(e).x>G.w*.58:pt(e).x<G.w*.42)){const c=S.set.stickFix?Ctl.home():pt(e);stick={id:e.pointerId,x:c.x,y:c.y};if(I.auto)press.run();const s=$('stick');if(!S.set.stickFix){s.style.transform=Ctl.size()!==1?`scale(${Ctl.size()})`:'';s.style.margin='';s.style.left=c.x+'px';s.style.top=c.y+'px'}s.classList.add('on')}
    else looks.set(e.pointerId,pt(e))});
  h.addEventListener('pointermove',e=>{const c=pt(e);
    if(stick&&e.pointerId===stick.id){let x=c.x-stick.x,y=c.y-stick.y;const Z=Ctl.size();stick.up=y<-88*Z&&Math.abs(x)<45*Z;$('bRun').classList.toggle('on',stick.up);const d=Math.hypot(x,y),R=52*Z,k=d>R?R/d:1;x*=k;y*=k;$('nub').style.transform=`translate(${x/Z}px,${y/Z}px)`;I.mx=Math.abs(x)<6?0:x/R;I.my=Math.abs(y)<6?0:-y/R;I.sprint=!!S.set.tRun&&(I.sprint||I.my>.9)&&I.my>.1;return}
    const l=looks.get(e.pointerId);if(l){I.lx-=(c.x-l.x)*.0058;I.ly-=(c.y-l.y)*.0048*(S.set.invY?-1:1);l.x=c.x;l.y=c.y}});
  const up=e=>{if(e.pointerType==='mouse'&&!I.touch)return;
    if(stick&&e.pointerId===stick.id){$('bRun').classList.remove('on');if(stick.up)press.run();stick=null;I.mx=I.my=0;I.sprint=false;$('stick').classList.remove('on');Ctl.layout();$('nub').style.transform=''}const l=looks.get(e.pointerId);if(l){if(l.b){l.b.classList.remove('dn');if(l.n==='fire')I.fire=false;if(l.n==='crouch'){I.cb=false;if(!S.set.tCr&&G.me&&G.me.crouch&&!G.me.prone)stance(0)}if(l.n==='ads'&&!S.set.tAds&&I.ads)press.ads()}looks.delete(e.pointerId)}};
  addEventListener('pointerup',up);addEventListener('pointercancel',up);
  $('panel').addEventListener('click',e=>{const b=e.target.closest('[data-a]');if(b&&!b.disabled)UI.act(b)});$('pset').addEventListener('click',e=>{const b=e.target.closest('[data-a]');if(b&&!b.disabled)UI.act(b)});
  $('tabs').addEventListener('click',e=>{const b=e.target.closest('[data-t]');if(b){Snd.init();Snd.ui();if(!Snd.beat)Snd.music(true);UI.go(b.dataset.t)}});
  const rng=e=>{const k=e.target.dataset.s;if(k){S.set[k]=+e.target.value;if(k==='vol')Snd.vol(S.set.vol);const o=e.target.nextElementSibling;if(o)o.textContent=UI.val(k);if(k==='res'){clearTimeout(UI.rt);UI.rt=setTimeout(()=>Perf.apply('res'),160)}save()}};$('panel').addEventListener('input',rng);$('pset').addEventListener('input',rng);
  $('nm').addEventListener('input',e=>{S.name=e.target.value.slice(0,16);save()});
  const launch=(mode,i)=>{Snd.init();$('load').hidden=false;$('load').firstElementChild.textContent='جارٍ تجهيز الساحة';wide();if(!I.touch)lock();setTimeout(()=>{startMatch(mode,i);$('load').hidden=true},40)};
  $('start').onclick=()=>UI.tab==='camp'?launch('camp',UI.ci):launch(S.mode);$('again').onclick=()=>launch(...(UI.nx||[S.mode]));
  $('home').onclick=$('quit').onclick=()=>{G.paused=false;$('load').hidden=false;setTimeout(()=>{G.lobby();$('load').hidden=true},40)};
  // لمسة فتحت اللوحة لا تضغط زرًا داخلها: لا تُقبل نقرة لم تبدأ لمستها فوق اللوحة
  {const p=$('pause');let d=false;p.addEventListener('pointerdown',()=>d=true,true);p.addEventListener('click',e=>{if(e.detail&&!d){e.stopPropagation();e.preventDefault()}d=false},true)}
  $('resume').onclick=()=>UI.pause(false);$('lmv').onclick=()=>{Snd.ui();Ctl.edit('lobby')};$('pmv').onclick=()=>{Snd.ui();Ctl.edit('pause')}; $('upl').addEventListener('click',e=>{const b=e.target.closest('[data-u]');if(b)UI.upick(+b.dataset.u)});
}
{
  document.querySelectorAll('[data-i]').forEach(b=>b.insertAdjacentHTML('afterbegin',b.matches('.tb,#bRun')?sil(b.dataset.i):ico(b.dataset.i)));
  try{G.boot();bindInput();UI.frame();const T=$('load').firstElementChild;T.textContent='ظلال المرفأ، جارٍ تحميل الجنود والخامات';
    const tx=['brick_c','brick_n','concrete_c','concrete_n','plaster_c','plaster_n','wood_c','wood_n','asphalt_c'].map(k=>Gfx.loadImg(k,'assets/tex/'+k+'.jpg'));
    Promise.all([Sol.load().catch(e=>console.error('soldier',e)),Gfx.loadImg('skin','assets/skin.jpg'),Gfx.loadImg('fabric','assets/fabric.jpg'),Gfx.loadImg('fabric_n','assets/fabric_n.jpg'),...tx]).then(()=>{T.textContent='جارٍ تجهيز الساحة';setTimeout(()=>{G.lobby();$('load').hidden=true;requestAnimationFrame(G.frame)},30)})}
  catch(e){console.error(e);$('load').firstElementChild.textContent='تعذّر تشغيل الرسوم ثلاثية الأبعاد. فعّل WebGL أو جرّب متصفحًا آخر.'}
}
