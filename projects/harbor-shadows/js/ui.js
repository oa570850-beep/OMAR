'use strict';
// الواجهة: الردهة، شاشة اللعب، الإدخال
const $=id=>document.getElementById(id), esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const IC={fire:'M12 3v5M12 16v5M3 12h5M16 12h5M12 11v2',ads:'M12 5a7 7 0 1 0 0 14a7 7 0 1 0 0-14M12 2v6M12 16v6M2 12h6M16 12h6',jump:'M12 20V6M6 11l6-6l6 6M6 21h12',crouch:'M12 4v13M6 12l6 6l6-6M6 21h12',reload:'M19 8a8 8 0 1 0 1 6M20 3v6h-6',nade:'M12 8a6 6 0 1 0 0 12a6 6 0 1 0 0-12M10 8V4h5l3 3',swap:'M4 8h14l-4-4M20 16H6l4 4',pause:'M8 5v14M16 5v14',radar:'M12 12L18 6M4 12a8 8 0 0 1 8-8M12 20a8 8 0 0 0 8-8M8 12a4 4 0 0 1 4-4',strike:'M12 2v9M8 8l4 4l4-4M4 20l4-4M20 20l-4-4M12 21v-5',drone:'M9 10h6v4H9zM9 10L5 6M15 10l4-4M9 14l-4 4M15 14l4 4M2 6h6M16 6h6',pulse:'M2 12h5l3-7l4 14l3-7h5',shield:'M12 3l8 3v6c0 5-4 8-8 9c-4-1-8-4-8-9V6z',heal:'M12 5v14M5 12h14'};
const ico=n=>`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${IC[n]}"/></svg>`;
const mmss=t=>{t=Math.max(0,Math.ceil(t));return Math.floor(t/60)+':'+String(t%60).padStart(2,'0')};
const UI={tab:'play',sel:S.gun,
  show(...ids){for(const i of['lobby','hud','end','pause','ups'])$(i).hidden=!ids.includes(i)},
  frame(){document.body.classList.toggle('port',innerWidth<innerHeight)},
  // ——— الردهة ———
  lobby(){this.show('lobby');this.head();this.go(this.tab);Snd.music(true)},
  head(){const lv=levelOf(S.xp),a=xpAt(lv),b=xpAt(lv+1);$('lv').textContent=lv;$('rk').textContent=rankOf(S.xp);$('nm').value=S.name;$('xpb').style.width=(S.xp-a)/(b-a)*100+'%';$('xpt').textContent=`${S.xp-a} / ${b-a} خبرة`},
  go(t){this.tab=t;document.querySelectorAll('#tabs button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.t===t));$('panel').innerHTML=this['p_'+t]();$('panel').scrollTop=0;$('start').hidden=t!=='play';if(t==='gun')G.showGun(this.sel)},
  p_play(){const M=MODES[S.mode],mp=S.map[S.mode]||M.maps[0];
    return `<div class="modes">${Object.entries(MODES).map(([k,m])=>`<button class="mode" data-a="mode" data-v="${k}" aria-pressed="${k===S.mode}"><b>${m.n}</b><span>${m.d}</span></button>`).join('')}</div>
    <div class="row"><h3>الخريطة</h3><div class="seg">${M.maps.map(m=>`<button data-a="map" data-v="${m}" aria-pressed="${m===mp}">${MAPS[m]}</button>`).join('')}</div></div>
    <div class="row"><h3>صعوبة الخصوم</h3><div class="seg">${DIFF.map((d,i)=>`<button data-a="diff" data-v="${i}" aria-pressed="${i===S.diff}">${d.n}</button>`).join('')}</div></div>`},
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
  p_set(){const s=S.set,r=(k,n,a,b,st)=>`<label class="rng" for="s-${k}"><span>${n}</span><input id="s-${k}" type="range" min="${a}" max="${b}" step="${st}" value="${s[k]}" data-s="${k}"></label>`,g=(k,n,o)=>`<div class="row"><h3>${n}</h3><div class="seg">${o.map((x,i)=>`<button data-a="set" data-k="${k}" data-v="${i}" aria-pressed="${(s[k]||0)===i}">${x}</button>`).join('')}</div></div>`;
    return `${r('sens','حساسية النظر',.3,2.5,.05)}${r('adsSens','حساسية التصويب',.3,1.5,.05)}${r('vol','مستوى الصوت',0,1,.05)}${g('auto','إطلاق تلقائي (للّمس)',['متوقف','مفعّل'])}${g('q','جودة الرسوم',['خفيفة','متوازنة','عالية'])}${g('music','موسيقى الردهة',['متوقفة','مفعّلة'])}${g('padInv','عكس النظر عموديًا (ذراع التحكم)',['لا','نعم'])}
    <h2>مفاتيح الحاسوب</h2><dl class="keys">${[['W A S D','الحركة'],['Shift','ركض'],['Space','قفز'],['C','انحناء، وانزلاق أثناء الركض'],['زر الفأرة الأيسر','إطلاق'],['زر الفأرة الأيمن','تصويب'],['R','تلقيم'],['Q','تبديل السلاح'],['G','قنبلة'],['E','المهارة'],['3 4 5','رادار، غارة، مسيّرة'],['F','التقاط سلاح'],['Tab','النتائج'],['P أو Esc','إيقاف مؤقت']].map(k=>`<div><dt>${k[0]}</dt><dd>${k[1]}</dd></div>`).join('')}</dl>
    <h2>ذراع التحكم</h2><dl class="keys">${[['العصا اليسرى','الحركة، واضغطها للركض'],['العصا اليمنى','النظر'],['RT / R2','إطلاق'],['LT / L2','تصويب'],['الزر السفلي','قفز، واختيار في القوائم'],['الزر الأيمن','انحناء، ورجوع'],['الزر الأيسر','تلقيم، والتقاط سلاح'],['الزر العلوي','تبديل السلاح'],['LB / L1','قنبلة'],['RB / R1','المهارة'],['الأسهم','مكافآت التتابع، والالتقاط'],['Start','إيقاف مؤقت']].map(k=>`<div><dt>${k[0]}</dt><dd>${k[1]}</dd></div>`).join('')}</dl>`},
  act(b){const {a,v,k}=b.dataset;Snd.init();Snd.ui();
    if(a==='mode')S.mode=v;if(a==='map')S.map[S.mode]=v;if(a==='diff')S.diff=+v;if(a==='gun'){this.sel=v;SECONDARY.includes(v)?S.sec=v:S.gun=v}if(a==='att'){S.att[this.sel]=attOf(this.sel);S.att[this.sel][k]=v}if(a==='camo')S.camo[this.sel]=+v;if(a==='op')S.op=v;if(a==='skill')S.skill=v;
    if(a==='set'){S.set[k]=+v;if(k==='q'){Gfx.shQ=null;G.resize()}if(k==='music')Snd.music(+v)} save(); const y=$('panel').scrollTop,gx=[...document.querySelectorAll('.guns')].map(g=>g.scrollLeft);this.go(this.tab);$('panel').scrollTop=y;document.querySelectorAll('.guns').forEach((g,i)=>g.scrollLeft=gx[i]||0);if(['op','gun','att','camo'].includes(a))G.showOp();
    const f=[...$('panel').querySelectorAll('button')].find(q=>q.dataset.a===a&&q.dataset.v===v&&q.dataset.k===k);if(f)f.focus({preventScroll:true})},
  // ——— اللعب ———
  play(){this.show('hud');$('hud').className='m-'+G.mode+(I.touch?' touch':'');for(const i of['feed','medals'])$(i).innerHTML='';$('dead').hidden=true;$('scope').hidden=true;$('board').hidden=true;this.prompt(null);$('arcs').innerHTML='';
    $('bSkill').innerHTML=ico(S.skill)+'<u></u><kbd>E</kbd>';$('pts').innerHTML=G.pts.map(p=>`<b>${p.n}</b>`).join('');this.gun();if(!I.touch)lock()},
  gun(){const m=G.me;if(!m||!m.gun)return;const g=m.gun;$('gn').textContent=G.glide?'هبوط':g.st.n;$('am').textContent=G.glide?'–':g.ammo;$('rs').textContent=G.glide?'':g.res;$('am').className=g.ammo<=g.st.mag*.25?'low':'';$('nd').textContent=m.nades;STREAKS.forEach((s,i)=>$('st'+i).classList.toggle('on',!!m.have[i]))},
  feed(by,t,w,head){const c=a=>a.me?'me':a.team===0&&G.me.team===0?'al':'en',d=document.createElement('div');d.innerHTML=`${by?`<b class="${c(by)}">${esc(by.name)}</b>`:''}<i>${esc(w||'خارج المعركة')}${head?' · رأس':''}</i><b class="${c(t)}">${esc(t.name)}</b>`;$('feed').prepend(d);while($('feed').children.length>4)$('feed').lastChild.remove();setTimeout(()=>d.remove(),5000)},
  medal(n,p){const d=document.createElement('div');d.innerHTML=`<b>${n}</b><span>+${p}</span>`;$('medals').append(d);while($('medals').children.length>3)$('medals').firstChild.remove();setTimeout(()=>d.remove(),1900)},
  points(n){const e=$('ptn');e.textContent='+'+n;e.classList.remove('a');void e.offsetWidth;e.classList.add('a')},
  hit(h,k){const e=$('hm');e.className='';void e.offsetWidth;e.className='a'+(k?' k':h?' h':'')},
  hurt(by){const d=document.createElement('i');d.by=by.pos.clone();d.t=G.time;$('arcs').append(d);while($('arcs').children.length>4)$('arcs').firstChild.remove()},
  toast(t){const e=$('toast');e.textContent=t;e.classList.remove('a');void e.offsetWidth;e.classList.add('a')},
  scope(on){$('scope').hidden=!on}, prompt(t){$('take').hidden=!t;if(t)$('take').firstElementChild.textContent=t},
  respawn(by){const e=$('dead');e.hidden=!(G.me&&!G.me.alive);if(!e.hidden){$('dby').textContent=by?'أقصاك '+by.name:'خرجت من المعركة'}},
  board(){const br=G.mode==='br',r=G.actors.slice().sort((a,b)=>b.score-a.score||b.k-a.k).slice(0,12);return `<table><thead><tr><th>المقاتل</th><th>إقصاء</th><th>سقوط</th><th>النقاط</th></tr></thead><tbody>${r.map(a=>`<tr class="${a.me?'me':a.team===0?'al':'en'}"><td>${esc(a.name)}</td><td>${a.k}</td><td>${a.d}</td><td>${a.score}</td></tr>`).join('')}</tbody></table>`},
  hud(dt){
    const m=G.me;if(!m)return;const hp=Math.ceil(m.hp);$('hpv').textContent=hp;$('hpb').style.width=m.hp/m.max*100+'%';$('hpb').className=hp<35?'low':'';$('arb').style.width=Math.min(100,m.shield||m.armor)+'%';
    $('vig').style.opacity=m.alive?clamp(1-m.hp/m.max*1.35,0,.85)+(m.out?.35:0):.8;
    const s=m.gun.st,k=m.adsP||0,sp=lerp(s.hip*(1+Math.min(1,(m.spd||0)/6)*.7)*(1+(m.bloom||0)),s.ads,k),gap=Math.max(3,sp/(G.cam.fov*Math.PI/180)*innerHeight*.72);$('xh').style.setProperty('--g',gap.toFixed(1)+'px');$('xh').style.opacity=!m.alive||G.glide||k>.6&&!s.pel?0:1;$('xh').classList.toggle('foe',!!G.aim&&Math.hypot(G.aim.yy,G.aim.pp)<.05);
    const sk=$('bSkill');sk.classList.toggle('on',!(m.skT>0));sk.querySelector('u').style.height=(m.skT>0?m.skT/m.skM*100:0)+'%';$('rl').hidden=!(m.rel>0);if(m.rel>0)$('rl').firstElementChild.style.width=(1-m.rel/m.relT)*100+'%';
    if(!m.alive)$('dtm').textContent=['tdm','dom','ffa'].includes(G.mode)?'العودة خلال '+Math.max(1,Math.ceil(m.resp-G.time)):'';
    for(const d of[...$('arcs').children]){const a=G.time-d.t;if(a>1.3){d.remove();continue}const w=Math.atan2(-(d.by.x-m.pos.x),-(d.by.z-m.pos.z));d.style.transform=`rotate(${-angDiff(w,G.look.yaw)}rad)`;d.style.opacity=1-a/1.3}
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
    x.translate(n/2,n/2);x.rotate(G.look.yaw);x.scale(z,z);x.translate(-m.pos.x,-m.pos.z);x.drawImage(W.mapC,-W.X,-W.Z,W.X*2,W.Z*2);
    if(G.zone){const q=G.zone;x.lineWidth=2;x.strokeStyle='#ff6a45';x.beginPath();x.arc(q.x,q.z,q.r,0,7);x.stroke();x.lineWidth=1;x.strokeStyle='#fff';x.beginPath();x.arc(q.tx,q.tz,q.tr,0,7);x.stroke();for(const l of G.loot)if(l.k==='gun'){x.fillStyle='rgba(243,228,198,.8)';x.fillRect(l.x-.6,l.z-.6,1.2,1.2)}}
    const R=(n/2-9)/z,dot=(X,Z,c,r,edge)=>{let dx=X-m.pos.x,dz=Z-m.pos.z,d=Math.hypot(dx,dz);if(d>R){if(!edge)return;dx*=R/d;dz*=R/d}x.fillStyle=c;x.beginPath();x.arc(m.pos.x+dx,m.pos.z+dz,r/z,0,7);x.fill()};
    for(const p of G.pts){let dx=p.x-m.pos.x,dz=p.z-m.pos.z,d=Math.hypot(dx,dz);if(d>R){dx*=R/d;dz*=R/d}x.save();x.translate(m.pos.x+dx,m.pos.z+dz);x.rotate(-G.look.yaw);x.fillStyle=['#f3e4c6','#6fd0d8','#ff6a45'][p.own+1];x.font=`700 ${19/z}px Changa,sans-serif`;x.textAlign='center';x.textBaseline='middle';x.fillText(p.n,0,0);x.restore()}
    for(const a of G.actors)if(a.alive&&!a.me){if(!enemyOf(a,m))dot(a.pos.x,a.pos.z,'#6fd0d8',4.5);else if(G.time<G.radar||G.time<G.pulse||G.time-a.seen<1.2||a.look.bot)dot(a.pos.x,a.pos.z,'#ff5a3c',5,G.time<G.radar||a.look.bot)}
    x.restore();x.fillStyle='#fff';x.beginPath();x.moveTo(n/2,n/2-9);x.lineTo(n/2+6,n/2+7);x.lineTo(n/2,n/2+3);x.lineTo(n/2-6,n/2+7);x.fill();
  },
  upgrades(){G.paused=true;I.hold=true;if(document.exitPointerLock)document.exitPointerLock();const o=UPS.slice().sort(()=>Math.random()-.5).slice(0,3);this.uo=o;$('upl').innerHTML=o.map((u,i)=>`<button class="mode" data-u="${i}"><b>${u.n}</b><span>${u.d}</span></button>`).join('');$('upt').textContent='صمدت أمام الموجة '+G.wave;$('ups').hidden=false},
  upick(i){if($('ups').hidden||!this.uo[i])return;this.uo[i].f(G.me);$('ups').hidden=true;G.paused=false;Snd.medal(2);nextWave();if(!I.touch)lock()},
  pause(on){if(G.state!=='play'||!$('ups').hidden)return;G.paused=on;$('pause').hidden=!on;release();if(on){if(document.exitPointerLock)document.exitPointerLock();$('pset').innerHTML=this.p_set().split('<h2>')[0].split('<div class="row">')[0]}else if(!I.touch)lock()},
  end(o){setTimeout(()=>{this.show('end');const m=G.me,M=G.mode;$('et').textContent=M==='siege'?`صمدت حتى الموجة ${G.wave}`:M==='br'?(o.place===1?'أنت الناجي الأخير':`المركز ${o.place} من 25`):o.win?'انتصار':'هزيمة';$('end').className=o.win?'win':'';
    const f=M==='tdm'||M==='dom'?`${Math.floor(G.sc[0])} مقابل ${Math.floor(G.sc[1])}`:MODES[M].n;$('es').textContent=f;$('en').innerHTML=[['إقصاء',m.k],['سقوط',m.d],['إصابات رأس',m.heads||0],['الضرر',Math.round(m.dealt||0)]].map(x=>`<div><b>${x[1]}</b><span>${x[0]}</span></div>`).join('');
    const l0=levelOf(o.old),l1=levelOf(S.xp);$('ex').innerHTML=`<b>+${o.xp} خبرة</b><span>${l1>l0?`ارتقيت إلى المستوى ${l1}`:`المستوى ${l1}، ${rankOf(S.xp)}`}</span><i><u style="width:${(S.xp-xpAt(l1))/(xpAt(l1+1)-xpAt(l1))*100}%"></u></i>${o.done.map(d=>`<span class="dn">مهمة مكتملة: ${d}</span>`).join('')}`;$('eb').innerHTML=M==='br'||M==='siege'?'':this.board()},900)}
};
// ——— الإدخال ———
function lock(){const c=$('gl');try{const p=c.requestPointerLock&&c.requestPointerLock();if(p&&p.catch)p.catch(()=>{})}catch(e){}}
function release(){I.fire=I.ads=I.jump=I.sprint=false;I.mx=I.my=0;I.keys={};stick=null;looks.clear();const n=$('nub');if(n)n.style.transform=''}
function pollKeys(){
  const k=I.keys,x=(k.KeyD||k.ArrowRight?1:0)-(k.KeyA||k.ArrowLeft?1:0),y=(k.KeyW||k.ArrowUp?1:0)-(k.KeyS||k.ArrowDown?1:0);
  if(!stick){const l=Math.hypot(x,y)||1;I.mx=x/l;I.my=y/l;I.sprint=!!(k.ShiftLeft||k.ShiftRight)} I.crouch=!!k.KeyC||!!I.cb; if(I.edge) I.lx-=I.edge*.03; Pad.move();
}
const press={reload:()=>reload(),nade(){const m=G.me;if(m.alive&&m.nades>0&&!G.glide&&!(G.time<m.nt)){m.nades--;m.nt=G.time+.6;m.swap=.3;throwNade(m,fwd(G.look.yaw,G.look.pitch));UI.gun()}},swap(){const m=G.me;if(m.alive&&!G.glide)setSlot(1-m.slot)},skill:()=>useSkill(),st0:()=>useStreak(0),st1:()=>useStreak(1),st2:()=>useStreak(2),take:()=>takeLoot(),jump(){I.jump=true},crouch(){I.crouchTap=true;I.cb=true},pause:()=>UI.pause(true),ads(){I.ads=!I.ads;$('bAds').classList.toggle('on',I.ads)},score(){$('board').hidden=!$('board').hidden;if(!$('board').hidden)$('board').innerHTML=UI.board()}};
let stick=null; const looks=new Map();
function bindInput(){
  const playing=()=>G.state==='play'&&!G.paused, h=$('hud');
  addEventListener('keydown',e=>{
    if(e.target.matches&&e.target.matches('input[type=text]'))return; if(!$('ups').hidden&&/^Digit[123]$/.test(e.code)){UI.upick(+e.code[5]-1);return}
    if(e.code==='KeyP'||e.code==='Escape'){if(G.state==='play'&&!e.repeat)UI.pause(!G.paused);return} if(!playing())return; I.keys[e.code]=true; if(['Space','Tab','ArrowUp','ArrowDown'].includes(e.code))e.preventDefault(); if(e.repeat)return;
    const f={Space:'jump',KeyC:'crouch',KeyR:'reload',KeyG:'nade',KeyQ:'swap',KeyE:'skill',KeyF:'take',Digit3:'st0',Digit4:'st1',Digit5:'st2',Tab:'score'}[e.code];if(f)press[f]();if(e.code==='Digit1'&&G.me.slots[0]&&!G.glide)setSlot(0);if(e.code==='Digit2'&&!G.glide)setSlot(1)});
  addEventListener('keyup',e=>{I.keys[e.code]=false;if(e.code==='KeyC')I.cb=false;if(e.code==='Tab')$('board').hidden=true});
  addEventListener('blur',()=>{if(playing())UI.pause(true)}); document.addEventListener('visibilitychange',()=>{if(document.hidden&&playing())UI.pause(true)});
  document.addEventListener('pointerlockchange',()=>{const l=document.pointerLockElement===$('gl');if(I.locked&&!l&&playing()&&!I.hold)UI.pause(true);I.locked=l;I.hold=false;I.edge=0});
  addEventListener('mousemove',e=>{if(!playing()||I.touch)return;const k=.0022*(e.movementX||0);if(Math.abs(e.movementX)<400){I.lx-=k;I.ly-=.0022*(e.movementY||0)} I.edge=I.locked?0:e.clientX<24?-1:e.clientX>innerWidth-24?1:0});
  addEventListener('contextmenu',e=>{if(G.state==='play')e.preventDefault()});
  addEventListener('pointerdown',e=>{ // على النافذة: عند قفل المؤشر تصل الأحداث إلى اللوحة لا إلى الواجهة
    if(!playing())return; if(e.pointerType==='touch'&&!I.touch){I.touch=true;h.classList.add('touch')} const b=e.target.closest('[data-b]');
    if(e.pointerType==='mouse'&&!I.touch){if(b){press[b.dataset.b]&&press[b.dataset.b]();return}if(!I.locked)lock();if(e.button===0)I.fire=true;if(e.button===2)I.ads=true;return}
    e.preventDefault();try{h.setPointerCapture(e.pointerId)}catch(_){}
    if(b){const n=b.dataset.b;b.classList.add('dn');if(n==='fire'){I.fire=true}else press[n]&&press[n]();looks.set(e.pointerId,{x:e.clientX,y:e.clientY,b,n})}
    else if(e.clientX<innerWidth*.42&&!stick){stick={id:e.pointerId,x:e.clientX,y:e.clientY};const s=$('stick');s.style.left=e.clientX+'px';s.style.top=e.clientY+'px';s.classList.add('on')}
    else looks.set(e.pointerId,{x:e.clientX,y:e.clientY})});
  h.addEventListener('pointermove',e=>{
    if(stick&&e.pointerId===stick.id){let x=e.clientX-stick.x,y=e.clientY-stick.y;const d=Math.hypot(x,y),R=52,k=d>R?R/d:1;x*=k;y*=k;$('nub').style.transform=`translate(${x}px,${y}px)`;I.mx=Math.abs(x)<6?0:x/R;I.my=Math.abs(y)<6?0:-y/R;return}
    const l=looks.get(e.pointerId);if(l){I.lx-=(e.clientX-l.x)*.0058;I.ly-=(e.clientY-l.y)*.0048;l.x=e.clientX;l.y=e.clientY}});
  const up=e=>{if(e.pointerType==='mouse'&&!I.touch){if(e.button===0)I.fire=false;if(e.button===2)I.ads=false;return}
    if(stick&&e.pointerId===stick.id){stick=null;I.mx=I.my=0;$('stick').classList.remove('on');$('nub').style.transform=''}const l=looks.get(e.pointerId);if(l){if(l.b){l.b.classList.remove('dn');if(l.n==='fire')I.fire=false;if(l.n==='crouch')I.cb=false}looks.delete(e.pointerId)}};
  addEventListener('pointerup',up);addEventListener('pointercancel',up);
  $('panel').addEventListener('click',e=>{const b=e.target.closest('[data-a]');if(b&&!b.disabled)UI.act(b)});
  $('tabs').addEventListener('click',e=>{const b=e.target.closest('[data-t]');if(b){Snd.init();Snd.ui();if(!Snd.beat)Snd.music(true);UI.go(b.dataset.t)}});
  const rng=e=>{const k=e.target.dataset.s;if(k){S.set[k]=+e.target.value;if(k==='vol')Snd.vol(S.set.vol);save()}};$('panel').addEventListener('input',rng);$('pset').addEventListener('input',rng);
  $('nm').addEventListener('input',e=>{S.name=e.target.value.slice(0,16);save()});
  $('start').onclick=$('again').onclick=()=>{Snd.init();$('load').hidden=false;$('load').firstElementChild.textContent='جارٍ تجهيز الساحة';if(I.touch&&document.documentElement.requestFullscreen&&innerWidth>innerHeight)document.documentElement.requestFullscreen().catch(()=>{});if(!I.touch)lock();setTimeout(()=>{startMatch();$('load').hidden=true},40)};
  $('home').onclick=$('quit').onclick=()=>{G.paused=false;$('load').hidden=false;setTimeout(()=>{G.lobby();$('load').hidden=true},40)};
  $('resume').onclick=()=>UI.pause(false); $('upl').addEventListener('click',e=>{const b=e.target.closest('[data-u]');if(b)UI.upick(+b.dataset.u)});
}
{
  document.querySelectorAll('[data-i]').forEach(b=>b.insertAdjacentHTML('afterbegin',ico(b.dataset.i)));
  try{G.boot();bindInput();UI.frame();const T=$('load').firstElementChild;T.textContent='ظلال المرفأ، جارٍ تحميل الجنود والخامات';
    const tx=['brick_c','brick_n','concrete_c','concrete_n','plaster_c','plaster_n','wood_c','wood_n','asphalt_c'].map(k=>Gfx.loadImg(k,'assets/tex/'+k+'.jpg'));
    Promise.all([Sol.load().catch(e=>console.error('soldier',e)),Gfx.loadImg('skin','assets/skin.jpg'),Gfx.loadImg('fabric','assets/fabric.jpg'),Gfx.loadImg('fabric_n','assets/fabric_n.jpg'),...tx]).then(()=>{T.textContent='جارٍ تجهيز الساحة';setTimeout(()=>{G.lobby();$('load').hidden=true;requestAnimationFrame(G.frame)},30)})}
  catch(e){console.error(e);$('load').firstElementChild.textContent='تعذّر تشغيل الرسوم ثلاثية الأبعاد. فعّل WebGL أو جرّب متصفحًا آخر.'}
}
