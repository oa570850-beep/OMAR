'use strict';
// ذراع التحكم: أي ذراع يعرّفها المتصفح بالتخطيط القياسي، والأزرار بحسب موضعها لا بحسب الحرف المطبوع عليها
const Pad={
  DEAD:.15,TRIG:.3,on:false,b:[],mx:0,my:0,run:false,t:0,hp:0,am:0,
  // منطقة ميتة دائرية ثم استجابة منحنية تمنح دقة قرب المركز
  stick(x,y){const l=Math.hypot(x,y);if(l<this.DEAD)return[0,0];const k=Math.min(1,(l-this.DEAD)/(1-this.DEAD))/l;return[x*k,y*k]},
  find(){const l=navigator.getGamepads?navigator.getGamepads():[];let f=null;for(const p of l)if(p&&p.connected&&(p.mapping==='standard'||p.buttons.length>=16)){if(p.buttons.some(b=>b.pressed))return p;f=f||p}return f},
  poll(dt){
    const p=this.find();if(!p){if(this.on){this.on=false;this.b=[];this.mx=this.my=0;I.fire=I.ads=false;if(G.state==='play'&&!G.paused)UI.pause(true)}return}
    if(!this.on){this.on=true;if(G.state==='play')UI.toast('اتصلت ذراع التحكم')}
    const was=this.b,now=p.buttons.map((b,i)=>i===6||i===7?b.value>this.TRIG||b.pressed:b.pressed),hit=i=>now[i]&&!was[i],off=i=>!now[i]&&was[i];this.b=now;
    if(Ctl.cap&&Ctl.cap.kind==='pad'){for(let i=0;i<17;i++)if(hit(i)){Ctl.done(i);break}return}
    [this.mx,this.my]=this.stick(p.axes[0]||0,-(p.axes[1]||0));
    if(G.state!=='play'||G.paused){this.run=false;this.menu(hit,dt);return}
    const B=a=>Ctl.btn(a),H=a=>hit(B(a)),O=a=>off(B(a));if(H('pause')){UI.pause(true);return}
    const[x,y]=this.stick(p.axes[2]||0,p.axes[3]||0),l=Math.hypot(x,y),v=l*dt*3.4;I.lx-=x*v;I.ly-=y*v*.75*(S.set.padInv?-1:1);
    if(H('fire'))I.fire=true;if(O('fire'))I.fire=false;if(H('ads'))I.ads=S.set.adsTog?!I.ads:true;if(O('ads')&&!S.set.adsTog)I.ads=false;
    for(const a of['jump','crouch','prone','swap','nade','skill','st0','st1','st2','take','melee','leanL','leanR'])if(H(a))press[a]();if(O('crouch'))I.cb=false;
    if(H('reload')){if(G.mode==='br'||G.mode==='camp'&&(C.near||G.near))press.take();else press.reload()}if(H('score')||O('score'))press.score();if(H('run'))this.run=!this.run;if(this.my<.4)this.run=false;
    // اهتزاز عند الإصابة والإطلاق
    const m=G.me,a=m.gun?m.gun.ammo:0;if(m.hp<this.hp-1)this.shake(p,.7,.5,160);else if(a===this.am-1)this.shake(p,.12,.3,45);this.hp=m.hp;this.am=a;
  },
  buzz(s,w,d){const p=this.on&&this.find();if(p)this.shake(p,s,w,d)},
  shake(p,s,w,d){const v=p.vibrationActuator;if(v&&v.playEffect)try{const r=v.playEffect('dual-rumble',{duration:d,strongMagnitude:s,weakMagnitude:w});if(r&&r.catch)r.catch(()=>{})}catch(e){}},
  // يُستدعى بعد لوحة المفاتيح: العصا تغلبها حين تتحرك
  move(){if(!this.on||!(this.mx||this.my))return;I.mx=this.mx;I.my=this.my;I.sprint=this.run},
  box:()=>['ups','pause','end','lobby'].map($).find(e=>e&&!e.hidden),
  // تنقّل بالتركيز في القوائم، تستعمله ذراع التحكم وأسهم لوحة المفاتيح
  nav(x,y){const box=this.box();if(!box)return;const L=[...box.querySelectorAll('button,input[type=range]')].filter(e=>!e.disabled&&e.offsetParent);let c=document.activeElement;if(!L.includes(c))c=null;
    let n=null;if(!c)n=box.querySelector('.go')||L[0];else{const r=c.getBoundingClientRect(),cx=r.x+r.width/2,cy=r.y+r.height/2;let bd=1e9;for(const e of L){if(e===c)continue;const q=e.getBoundingClientRect(),dx=q.x+q.width/2-cx,dy=q.y+q.height/2-cy,a=dx*x+dy*y,s=Math.abs(dx*y)+Math.abs(dy*x);if(a<4)continue;const d=a+s*2.2;if(d<bd){bd=d;n=e}}}if(n){n.focus({focusVisible:true});n.scrollIntoView({block:'nearest'});Snd.ui()}},
  menu(hit,dt){
    if(!$('load').hidden)return;if(Ctl.ed){if(hit(1))Ctl.close(true);return}const box=this.box();if(!box)return;
    if(box.id==='pause'&&(hit(9)||hit(1))){UI.pause(false);return}
    this.t-=dt;let x=(hit(15)?1:0)-(hit(14)?1:0),y=(hit(13)?1:0)-(hit(12)?1:0);if(!x&&!y&&Math.hypot(this.mx,this.my)>.6){if(this.t<=0){this.t=.22;if(Math.abs(this.mx)>Math.abs(this.my))x=Math.sign(this.mx);else y=-Math.sign(this.my)}}else if(Math.hypot(this.mx,this.my)<.3)this.t=0;
    const L=[...box.querySelectorAll('button,input[type=range]')].filter(e=>!e.disabled&&e.offsetParent);let c=document.activeElement;if(!L.includes(c))c=null;
    if(c&&c.type==='range'&&x){c[x>0===(getComputedStyle(c).direction!=='rtl')?'stepUp':'stepDown']();c.dispatchEvent(new Event('input',{bubbles:true}));return}
    if(x||y)this.nav(x,y);
    if(hit(0)){const e=c||box.querySelector('.go')||L[0],t=e.dataset.t||e.dataset.a&&[e.dataset.a,e.dataset.k,e.dataset.v,e.dataset.id].map(v=>v===undefined?'':v).join();e.click();
      // اللوحة تُعاد كتابتها بعد النقر: أعد التركيز إلى الزر نفسه
      if(t&&!document.contains(e)){const n=[...box.querySelectorAll('[data-a]')].find(b=>[b.dataset.a,b.dataset.k,b.dataset.v,b.dataset.id].map(v=>v===undefined?'':v).join()===t);if(n)n.focus({focusVisible:true})}}
  }
};
