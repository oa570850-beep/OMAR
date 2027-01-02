'use strict';
// نواة اللعبة
const G = window.G = {state:'boot', actors:[], look:{yaw:0,pitch:0}, time:0, map:null, cam:null, paused:false};
const I = {mx:0,my:0,fire:false,ads:false,jump:false,crouch:false,sprint:false,lx:0,ly:0,touch:matchMedia('(pointer:coarse)').matches,locked:false,keys:{}};
const enemyOf=(a,b)=>a.team!==b.team;
const EYE=1.62, tmp=new THREE.Vector3(), tmp2=new THREE.Vector3();
const eyeOf=a=>({x:a.pos.x,y:a.pos.y+(a.prone?.42:a.crouch?1.05:EYE)*(a.scale||1),z:a.pos.z});
const chestOf=a=>({x:a.pos.x,y:a.pos.y+(a.prone?.3:a.crouch?.7:1.2)*(a.scale||1),z:a.pos.z});
const fwd=(y,p,o=new THREE.Vector3())=>o.set(-Math.sin(y)*Math.cos(p),Math.sin(p),-Math.cos(y)*Math.cos(p));

G.boot=function(){
  Perf.chunks();
  const r=G.r=new THREE.WebGLRenderer({canvas:document.getElementById('gl'),antialias:S.set.q===0,powerPreference:'high-performance'});
  r.outputEncoding=THREE.sRGBEncoding; r.toneMapping=THREE.ACESFilmicToneMapping; r.toneMappingExposure=.9; r.shadowMap.enabled=true; r.shadowMap.type=THREE.PCFSoftShadowMap; r.shadowMap.autoUpdate=false; r.autoClear=false;
  G.scene=new THREE.Scene(); G.scene.autoUpdate=false; G.cam=new THREE.PerspectiveCamera(72,1,.1,600); G.cam.rotation.order='YXZ'; G.cam.layers.enable(1);
  G.vs=new THREE.Scene(); G.vc=new THREE.PerspectiveCamera(52,1,.01,10); G.vh=new THREE.HemisphereLight(0xffffff,0x444444,1); G.vd=new THREE.DirectionalLight(0xffffff,1.6); G.vd.position.set(-1,2,1.4); G.vs.add(G.vh,G.vd); G.vc.layers.enable(1); G.flash=new THREE.PointLight(0xffb868,0,16,1.8); G.scene.add(G.flash); G.hold=new THREE.Group(); G.vs.add(G.hold);
  Day.start(); FX.init(); Feel.init(); addEventListener('resize',G.resize); G.resize();
};
G.resize=function(){
  const pw=innerWidth,ph=innerHeight,rot=G.rot=I.touch&&ph>pw,w=G.w=rot?ph:pw,h=G.h=rot?pw:ph,q=[.75,1.25,1.5][S.set.q]; G.pr0=Math.min(devicePixelRatio||1,q); G.pr=G.pr0*S.set.res*Perf.scale(); G.r.setPixelRatio(G.pr); G.r.setSize(w,h,false);
  G.cam.aspect=G.vc.aspect=w/h; G.port=w<h; G.vc.fov=G.port?86:52; G.vc.updateProjectionMatrix(); G.cam.updateProjectionMatrix(); Gfx.setup(); if(typeof UI!=="undefined"&&UI.frame) UI.frame();
};
G.sizePx=function(){G.pr=G.pr0*S.set.res*Perf.scale();G.r.setPixelRatio(G.pr);Gfx.setup()};
G.loadMap=function(id){
  if(G.map&&G.map.id===id&&G.map.tod===(S.set.tod||0)) return; if(G.map) G.map.dispose(G.scene);
  const W=G.map=new World(id); G.scene.add(W.group); G.scene.fog=W.fog; W.sand=/souk|island/.test(id); Gfx.shQ=null; const fa=W.sea?620:445;if(G.cam.far!==fa){G.cam.far=fa;G.cam.updateProjectionMatrix()} if(Gfx.post&&!!Gfx.post.t.sd!==!!(W.sea&&(!I.touch||S.set.q>1)))Gfx.setup(); Neon.world(W); Day.env(W); Neon.settle();
};

// ——— المؤثرات ———
// الظل الدائري القديم يبقى للجودة الخفيفة فقط
// تفضيل تقليل الحركة في الجهاز
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
const FX={
  init(){
    const spot=(st)=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),g=x.createRadialGradient(32,32,0,32,32,32);st.forEach(s=>g.addColorStop(s[0],s[1]));x.fillStyle=g;x.fillRect(0,0,64,64);return new THREE.CanvasTexture(c)};
    const fl=spot([[0,'#fff'],[.14,'#fff'],[.3,'rgba(255,190,90,.75)'],[.55,'rgba(255,80,40,.3)'],[.8,'rgba(70,120,255,.12)'],[1,'rgba(60,90,255,0)']]),
      // لهب الفوهة: قلب أبيض وألسنة ملوّنة الأطراف
      mf=(()=>{const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');x.globalCompositeOperation='lighter';for(let i=0;i<9;i++){const a=i*.698+Math.random()*.3,L=34+(i%3)*13;x.save();x.translate(64,64);x.rotate(a);const g=x.createLinearGradient(0,0,L,0);g.addColorStop(0,'rgba(255,240,210,.8)');g.addColorStop(.35,'rgba(255,150,50,.55)');g.addColorStop(.75,'rgba(255,50,40,.25)');g.addColorStop(1,'rgba(70,110,255,0)');x.fillStyle=g;x.beginPath();x.moveTo(0,-9);x.quadraticCurveTo(L*.5,-5,L,0);x.quadraticCurveTo(L*.5,5,0,9);x.fill();x.restore()}const g=x.createRadialGradient(64,64,0,64,64,22);g.addColorStop(0,'#fff');g.addColorStop(.45,'rgba(255,235,200,.8)');g.addColorStop(1,'rgba(255,140,60,0)');x.fillStyle=g;x.fillRect(0,0,128,128);return new THREE.CanvasTexture(c)})(), sm=spot([[0,'rgba(255,255,255,.85)'],[.5,'rgba(255,255,255,.4)'],[1,'rgba(255,255,255,0)']]), sh=spot([[0,'rgba(0,0,0,.62)'],[.55,'rgba(0,0,0,.38)'],[1,'rgba(0,0,0,0)']]);
    this.flT=mf; this.shM=new THREE.MeshBasicMaterial({map:sh,transparent:true,depthWrite:false}); this.shG=new THREE.PlaneGeometry(1.35,1.35).rotateX(-Math.PI/2);
    const s=G.scene; this.tr=[];this.sp=[];this.dc=[];this.flame=[];
    const tg=new THREE.BoxGeometry(.018,.018,1).translate(0,0,-.5);
    for(let i=0;i<36;i++){const m=new THREE.Mesh(tg,new THREE.MeshBasicMaterial({color:0xffe0a0,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false}));m.visible=false;s.add(m);this.tr.push({m,l:0})}
    for(let i=0;i<44;i++){const m=new THREE.Sprite(new THREE.SpriteMaterial({map:sm,transparent:true,depthWrite:false}));m.visible=false;s.add(m);this.sp.push({m,l:0,a:sm,b:fl})}
    const dm=new THREE.MeshBasicMaterial({map:sh,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4});
    for(let i=0;i<60;i++){const m=new THREE.Mesh(new THREE.PlaneGeometry(.2,.2),dm);m.visible=false;s.add(m);this.dc.push(m)} this.di=0;
    const n=this.n=320; this.P=new Float32Array(n*3).fill(-99);this.C=new Float32Array(n*3);this.V=new Float32Array(n*3);this.L=new Float32Array(n);this.pi=0;
    const g=this.pg=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(this.P,3));g.setAttribute('color',new THREE.BufferAttribute(this.C,3));
    const pts=new THREE.Points(g,new THREE.PointsMaterial({size:.07,vertexColors:true}));pts.frustumCulled=false;s.add(pts);
    this.vf=new THREE.Sprite(new THREE.SpriteMaterial({map:mf,blending:THREE.AdditiveBlending,transparent:true,depthTest:false,depthWrite:false}));this.vf.visible=false;this.vf.material.color.setRGB(2,1.9,1.9);
  },
  part(p,n,hex,v=3,up=1.5,hot=1){if(I.touch&&S.set.q<2)n=Math.ceil(n*.5);const c=lin(hex).multiplyScalar(hot);for(let k=0;k<n;k++){const i=this.pi=(this.pi+1)%this.n;this.P.set([p.x,p.y,p.z],i*3);this.V.set([rnd(-v,v),rnd(0,v)+up,rnd(-v,v)],i*3);const s=rnd(.6,1.1);this.C.set([c.r*s,c.g*s,c.b*s],i*3);this.L[i]=rnd(.25,.7)}},
  tracer(a,b){const t=this.tr.find(t=>t.l<=0);if(!t)return;const d=tmp.copy(b).sub(a),L=d.length();if(L<2)return;t.a=a.clone();t.d=d.clone().multiplyScalar(1/L);t.L=L;t.q=0;t.l=1;t.m.position.copy(a);t.m.lookAt(a.x-t.d.x,a.y-t.d.y,a.z-t.d.z);t.m.visible=true},
  puff(p,s0,s1,life,hex,fire,vy=0){const t=this.sp.find(t=>t.l<=0)||this.sp[0];t.m.material.map=fire?t.b:t.a;t.m.material.blending=fire?THREE.AdditiveBlending:THREE.NormalBlending;t.m.material.color=lin(hex);if(fire)t.m.material.color.multiplyScalar(2.2);t.m.material.rotation=rnd(6);t.m.position.copy(p);t.s0=s0;t.s1=s1;t.l=t.T=life;t.vy=vy;t.o=fire?1:.6;t.m.visible=true;t.m.scale.setScalar(s0)},
  impact(p,n,m){Feel.impact(p,n,m)},
  decal(p,n,z=.2){const d=this.dc[this.di=(this.di+1)%60];d.position.copy(p).addScaledVector(n,.012);d.lookAt(tmp.copy(d.position).add(n));d.scale.setScalar(z/.2);d.visible=true},
  boom(p){G.flash.position.set(p.x,p.y+1,p.z);G.flash.intensity=14;for(let i=0;i<4;i++)this.puff(tmp2.set(p.x+rnd(-.8,.8),p.y+rnd(.2,1.3),p.z+rnd(-.8,.8)),1.4,5,.38,0xffffff,true);for(let i=0;i<6;i++)this.puff(tmp2.set(p.x+rnd(-1.3,1.3),p.y+rnd(.2,1.4),p.z+rnd(-1.3,1.3)),1.2,4.6,1.6,0x4a4038,false,1);this.part(p,34,0xffa04a,8,3);Snd.boom(p);Feel.boom(p);const d=Math.hypot(p.x-G.cam.position.x,p.z-G.cam.position.z);G.shake=Math.min(1,(G.shake||0)+Math.max(0,1-d/22))},
  update(dt){
    for(const t of this.tr)if(t.l>0){t.q+=dt*230;const e=Math.min(t.q+9,t.L);t.m.position.copy(t.a).addScaledVector(t.d,Math.min(t.q,t.L));t.m.scale.z=Math.max(.01,e-t.q);if(t.q>=t.L){t.l=0;t.m.visible=false}}
    for(const t of this.sp)if(t.l>0){t.l-=dt;const k=1-Math.max(0,t.l)/t.T;t.m.scale.setScalar(lerp(t.s0,t.s1,Math.sqrt(k)));t.m.material.opacity=t.o*(1-k);t.m.position.y+=t.vy*dt;if(t.l<=0)t.m.visible=false}
    for(let i=0;i<this.n;i++)if(this.L[i]>0){this.L[i]-=dt;const j=i*3;this.V[j+1]-=11*dt;for(let k=0;k<3;k++)this.P[j+k]+=this.V[j+k]*dt;if(this.P[j+1]<.02&&this.V[j+1]<0)this.V[j+1]*=-.3;if(this.L[i]<=0)this.P[j+1]=-99}
    this.pg.attributes.position.needsUpdate=true;this.pg.attributes.color.needsUpdate=true;
  },
  clear(){for(const d of this.dc)d.visible=false;for(const t of this.tr.concat(this.sp)){t.l=0;t.m.visible=false}}
};
// علامات عائمة فوق المقاتلين والنقاط
const markCache={};
function marker(txt,col,size=.05,depth=false){
  const k=txt+col; if(!markCache[k]){const c=document.createElement('canvas');c.width=c.height=96;const x=c.getContext('2d');x.translate(48,48);x.fillStyle=col;x.strokeStyle='rgba(10,20,22,.75)';x.lineWidth=6;x.beginPath();
    if(txt==='v'){x.moveTo(-26,-18);x.lineTo(0,18);x.lineTo(26,-18);x.lineTo(0,-6);x.closePath()}else{x.moveTo(0,-42);x.lineTo(42,0);x.lineTo(0,42);x.lineTo(-42,0);x.closePath()} x.stroke();x.fill();
    if(txt!=='v'&&txt!=='!'){x.fillStyle='#10201f';x.font='700 40px Changa,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText(txt,0,2)} markCache[k]=new THREE.CanvasTexture(c)}
  const s=new THREE.Sprite(new THREE.SpriteMaterial({map:markCache[k],transparent:true,depthTest:depth,depthWrite:false,sizeAttenuation:false,fog:false})); s.scale.setScalar(size); s.renderOrder=20; return s;
}

// ——— المقاتلون ———
const BLUE=0x4fb3bf, RED=0xe0452b;
function newActor(o){
  const a=Object.assign({pos:V3(0,0,0),vel:V3(0,0,0),yaw:0,pitch:0,hp:100,max:100,alive:false,k:0,d:0,score:0,streak:0,crouch:false,armor:0,shotAt:-9,hurtAt:-9,seen:-9,spd:0},o);
  if(!a.me){
    a.gun={id:a.gunId,att:a.att||{},st:gunStats(a.gunId,a.att||{})}; a.ammo=a.gun.st.mag;
    a.m=buildSoldier(a.look,a.gunId,a.att||{},a.camo||0x3b4448); a.m.root.traverse(q=>{if(q.isMesh)q.receiveShadow=q.castShadow=true}); a.root=a.m.root; if(a.scale)a.root.scale.setScalar(a.scale);
    a.sh=new THREE.Mesh(FX.shG,FX.shM); a.sh.position.y=.03; G.scene.add(a.root,a.sh); a.root.visible=a.sh.visible=false;
    a.mk=marker(a.team===0?'v':'!',a.team===0?'#6fd0d8':'#ff5a3c',.032); G.scene.add(a.mk); a.mk.visible=false;
    a.fl=new THREE.Sprite(new THREE.SpriteMaterial({map:FX.flT,blending:THREE.AdditiveBlending,transparent:true,depthWrite:false})); a.fl.visible=false; a.fl.material.color.setRGB(2,1.9,1.9); a.fl.scale.setScalar(.6); if(a.m.real){a.m.muzzle.obj.add(a.fl);a.fl.position.set(0,.056,a.m.muzzle.muzzle-.04)}else a.root.add(a.fl);
    a.ai={path:[],i:0,re:0,tgt:null,see:0,next:0,burst:0,str:1,strT:0,err:1};
  }
  G.actors.push(a); return a;
}
function removeActor(a){if(a.m.real)Sol.free(a.m);else if(a.m.skel)a.m.skel.dispose();G.scene.remove(a.root,a.sh,a.mk);const i=G.actors.indexOf(a);if(i>=0)G.actors.splice(i,1)}
function spawnPos(a){
  const W=G.map; let best=null,bs=-1e9; const foes=G.actors.filter(b=>b.alive&&b!==a&&enemyOf(a,b));
  for(let i=0;i<22;i++){const p=W.rand();let s=rnd(6),d=60;for(const f of foes){const e=Math.hypot(f.pos.x-p.x,f.pos.z-p.z);if(e<d)d=e}
    s+=Math.min(d,26)*2; if(d<34&&foes.some(f=>Math.hypot(f.pos.x-p.x,f.pos.z-p.z)<34&&W.clear({x:p.x,y:1.4,z:p.z},eyeOf(f))))s-=30;
    if(G.mode==='tdm'||G.mode==='dom'){const fst=G.t<3;s+=(a.team===0?-p.x:p.x)*(fst?4:.25)} if(s>bs){bs=s;best=p}}
  return best;
}
function spawn(a,p){
  p=p||spawnPos(a); a.pos.set(p.x,G.map.floor(p.x,p.z,0),p.z); a.vel.set(0,0,0); a.hp=a.max; a.alive=true; a.streak=0; a.safe=G.time+1.6; a.dead=0; a.shield=0; a.crouch=a.prone=false;
  a.yaw=Math.atan2(p.x,p.z); // نحو المركز
  if(a.me){G.look.yaw=a.yaw;G.look.pitch=0;a.slots.forEach(g=>{if(g){g.ammo=g.st.mag;g.res=g.st.res}});a.nades=2;a.rel=0;a.eye=EYE;setSlot(a.slots[0]?0:1,true);UI.respawn(null)}
  else{a.ammo=a.gun.st.mag;a.root.visible=true;a.sh.visible=false;a.root.rotation.set(0,a.yaw,0);a.ai.path=[];a.ai.tgt=null;a.ai.re=0;a.ai.see=0}
}
function damage(t,dmg,by,o={}){
  if(!t.alive||G.state!=='play'||G.time<t.safe) return; if(by&&by!==t&&!enemyOf(by,t)) return;
  // الناجي الأخير: يتناقص الخصوم تدريجيًا على مدى المباراة لا دفعة واحدة
  if(G.mode==='br'&&by&&!by.me&&!t.me&&G.actors.filter(a=>a.alive).length<=2+24*Math.max(0,1-(G.t-15)/210)) dmg*=.03;
  if(t.shield>0){const s=Math.min(t.shield,dmg);t.shield-=s;dmg-=s}
  if(t.armor>0){const s=Math.min(t.armor,dmg*.6);t.armor-=s;dmg-=s}
  if(G.mode==='camp'){if(t.me)dmg*=C.DMG[S.diff]*.85**Math.min(4,C.sd);else if(t.team===0)dmg*=.25;else if(by&&by.team===0&&!by.me)dmg*=.45;if(t.calm){if(dmg<t.hp)C.raise();if(by&&by.me)dmg*=1.6}}
  t.hp-=dmg; t.hurtAt=G.time; Feel.hurt(t,by,dmg,o); if(by)t.lastBy=by;
  if(by&&by.me&&t!==by){UI.hit(o.head,t.hp<=0);Snd.hit(o.head);by.dealt=(by.dealt||0)+dmg}
  if(t.me){if(by&&by!==t)UI.hurt(by);if(G.time-(G.hs||0)>.12){Snd.hurt();G.hs=G.time}G.shake=Math.min(.6,(G.shake||0)+dmg*.004)}
  else if(by&&!t.ai.tgt&&by.alive){t.ai.tgt=by;t.ai.see=Math.min(t.ai.see,.1);t.ai.last={x:by.pos.x,z:by.pos.z}}
  if(t.hp<=0) kill(t,by,o);
}
function kill(t,by,o){
  t.alive=false; t.hp=0; t.d++; t.dead=G.time; t.resp=G.time+3.2; const self=!by||by===t;
  if(!self){by.k++;by.streak++;by.score+=100+(o.head?25:0);if(G.mode==='tdm')G.sc[by.team]++}
  if(t.root){t.fallY=rnd(-.6,.6);Feel.fall(t,by,o);t.sh.visible=false;t.mk.visible=false;t.fl.visible=false}
  if(!t.me) FX.part(chestOf(t),t.look&&t.look.bot?18:10,t.look&&t.look.bot?0xffb060:0xa8482e,2.4,1.5); if(t.look&&t.look.bot){if(t.boss)Mach.bossDown(t,by);if(t.look.heavy)FX.boom(V3(t.pos.x,t.pos.y+.6,t.pos.z));const c=V3(t.pos.x,t.pos.y+1.1,t.pos.z);FX.puff(c,.3,1.5,.22,0xffb45a,true);for(let i=0;i<3;i++)FX.puff(V3(c.x+rnd(.3)-.15,c.y+rnd(.3),c.z+rnd(.3)-.15),.4,1.7,1.5+i*.5,0x2b2a29,false,.7)}
  if(G.mode==='camp'&&t.team!==0)C.drop(t);
  UI.feed(self?null:by,t,o.nade?'قنبلة':o.w||'',o.head);
  if(by&&by.me&&!self) playerKill(t,o);
  if(t.me){S.st.d++;Snd.tone({f:220,fe:60,len:.8,v:.25,w:'sawtooth'});G.killer=self?null:by;I.fire=false;
    if(G.mode==='br'){const place=G.actors.filter(a=>a.alive).length+1;later(1.9,()=>endMatch(false,place))}
    else if(G.mode==='camp')C.fail(null);
    else if(G.mode==='siege') later(1.9,()=>endMatch(false)); else UI.respawn(self?null:by)}
  if(G.mode==='br'&&!t.me){dropLoot(t.pos); if(G.me.alive&&G.actors.filter(a=>a.alive).length===1){Feel.final();later(1.2,()=>endMatch(true,1))}}
}
function playerKill(t,o){
  const m=G.me,T=G.time; S.st.k++; mission('kills'); if(o.head){mission('heads');m.heads=(m.heads||0)+1} if(o.nade)mission('nades');
  if(o.gid) S.gk[o.gid]=(S.gk[o.gid]||0)+1; Snd.kill(); const d=Math.hypot(t.pos.x-m.pos.x,t.pos.z-m.pos.z);
  if(G.mode==='camp'){m.score+=100+(o.head?25:0);return}
  m.multi=T-(m.lastK||-9)<4?(m.multi||1)+1:1; m.lastK=T; let pts=100; const M=(n,p)=>{pts+=p;m.score+=p;UI.medal(n,p)};
  if(m.multi>1) M(['','','إقصاء مزدوج','إقصاء ثلاثي','إقصاء رباعي'][m.multi]||'إعصار المرفأ',25*Math.min(5,m.multi)); if(o.head) UI.medal('إصابة رأس',25); if(d>38&&!o.nade) M('من بعيد',50); if(G.killer===t){M('ثأر',25);G.killer=null} if(o.nade)M('ضربة متفجرة',25); if(m.streak===5)M('لا يُوقَف',75); if(m.streak===10)M('سيّد الساحة',150);
  UI.points(pts+(o.head?25:0)); if(m.multi>1||o.head) Snd.medal(m.multi);
  if(G.mode!=='br'){m.sk=(m.sk||0)+1;STREAKS.forEach((s,i)=>{const n=s.k*(G.mode==='siege'?4:1);if(m.streak%n===0&&!m.have[i]&&m.streak>0&&(i===2||m.streak<=n*3)){m.have[i]=true;UI.toast('جاهز: '+s.n);Snd.ui()}})}
  if(m.leech) m.hp=Math.min(m.max,m.hp+m.leech);
}
// ——— إطلاق النار ———
function rayActor(o,d,a,max){
  if(a.boss)return Mach.rayBoss(o,d,a,max);
  const s=a.scale||1,h=(a.prone?.36:a.crouch?1.12:1.66)*s,cx=a.pos.x-o.x,cz=a.pos.z-o.z; // الرأس كرة، والجسم أسطوانة
  const near=cx*d.x+cz*d.z+(a.pos.y+1-o.y)*d.y; if(near<-1||near>max+1) return null; let r=null;
  {const f=a.prone?.6:a.crouch?.18:0,ox=o.x-(a.pos.x-Math.sin(a.yaw)*f),oy=o.y-(a.pos.y+h),oz=o.z-(a.pos.z-Math.cos(a.yaw)*f),b=ox*d.x+oy*d.y+oz*d.z,c=ox*ox+oy*oy+oz*oz-(.185*s)**2,q=b*b-c;if(q>0){const t=-b-Math.sqrt(q);if(t>0&&t<max)r={t,head:true}}}
  {const A=d.x*d.x+d.z*d.z,B=-(cx*d.x+cz*d.z),C=cx*cx+cz*cz-(.31*s)**2,q=B*B-A*C;if(q>0&&A>1e-6){const t=(-B-Math.sqrt(q))/A,y=o.y+d.y*t-a.pos.y;if(t>0&&t<max&&y>0&&y<h-.14*s&&(!r||t<r.t))r={t,head:false}}}
  return r;
}
function fireRay(by,o,d,st,mul,from){
  const w=G.map.ray(o.x,o.y,o.z,d.x,d.y,d.z,st.rng>100?300:160); let hit=null,t=w.t;
  for(const a of G.actors){if(a===by||!a.alive||!enemyOf(a,by))continue;const h=rayActor(o,d,a,t);if(h){hit=[a,h.head];t=h.t}}
  const p=V3(o.x+d.x*t,o.y+d.y*t,o.z+d.z*t); if(from) FX.tracer(from,p); if(!by.me&&enemyOf(by,G.me)&&!(hit&&hit[0].me))Feel.whiz(o,p);
  if(hit){if(by.me&&G.mode==='camp')C.hits+=1/(st.pel||1);const fall=t>st.rng?Math.max(.5,1-(t-st.rng)/st.rng*.5):1;if(!hit[0].me)FX.part(p,4,hit[0].look&&hit[0].look.bot?0xffb060:0x9c3a26,1.2,.5);damage(hit[0],st.dmg*mul*fall*(hit[1]?1.6:1),by,{head:hit[1],w:st.n,gid:st.id,pel:st.pel})}
  else if(w.n){const n=V3(...w.n);FX.impact(p,n,w.m);Mach.hitWorld(p,n,by,st.dmg*mul);if(G.mode==='camp')C.hitWorld(p,by,st.dmg*mul)} return hit;
}
function spreadDir(yaw,pitch,s){const a=rnd(Math.PI*2),r=Math.sqrt(Math.random())*s;return fwd(yaw+Math.cos(a)*r,pitch+Math.sin(a)*r)}
function setSlot(i,now){const m=G.me;if(!m.slots[i])return;m.slot=i;m.gun=m.slots[i];m.rel=0;m.bq=0;m.swap=now?.25:.45;m.zoomed=false;const g=m.gun,op=OPERATORS.find(o=>o.id===S.op);
  if(G.view)G.hold.remove(G.view.obj);G.view=buildView(g.id,g.att,g.camo,op);G.hold.add(G.view.obj);G.view.obj.add(FX.vf);FX.vf.position.set(0,.056,G.view.muzzle-.03);FX.vf.visible=false;Snd.click(0,1600);UI.gun()}
function reload(){const m=G.me,g=m.gun;if(m.rel>0||g.ammo>=g.st.mag||g.res<=0||!m.alive||G.glide)return;m.bq=0;m.rel=m.relT=g.st.rel*(m.relK||1);Snd.reload(m.rel)}
function playerFire(cont){
  const m=G.me,g=m.gun,s=g.st; if(m.rel>0&&s.pel&&g.ammo>0) m.rel=0; if(m.rel>0||m.swap>0||G.time<(m.next||0)||G.glide) return;
  if(g.ammo<=0){m.bq=0;if(!I.dry){Snd.click(0,1200);I.dry=true}reload();return}
  if(!cont&&!s.auto&&I.semi&&!G.autoHit) return; I.semi=true; m.safe=Math.min(m.safe,G.time); m.next=G.time+60/s.rpm; g.ammo--; if(s.burst){m.bq=cont?m.bq-1:s.burst-1;if(m.bq<=0)m.next=G.time+.2} // رشقة ثلاثية
  m.shotAt=G.time; if(!s.sil)m.seen=G.time; if(G.mode==='camp'){C.shots++;if(!s.sil)C.noise(m.pos,30)}
  const cam=G.cam.position,k=m.adsP||0,mv=Math.min(1,m.spd/6),sp=lerp(s.hip*(1+mv*.7+(m.air?1.2:0)-(m.prone?.5:m.crouch?.25:0))*(1+(m.bloom||0)),s.ads*(1+mv*.6)*(m.prone?.6:m.crouch?.8:1),k); m.bloom=Math.min(1.2,(m.bloom||0)+.16);
  const f=fwd(G.look.yaw,G.look.pitch),r=tmp2.set(Math.cos(G.look.yaw),0,-Math.sin(G.look.yaw)),from=cam.clone().addScaledVector(f,.7).addScaledVector(r,.14*(1-k)).add(V3(0,-.1,0));
  for(let i=0;i<(s.pel||1);i++) fireRay(m,cam,spreadDir(G.look.yaw,G.look.pitch,sp),s,(m.dmgK||1)*(g.mul||1),i<3?from:null);
  const rc=s.rec*(m.prone?.55:m.crouch?.8:1)*(k>.5?.85:1); G.look.pitch=Math.min(1.5,G.look.pitch+rc); G.look.yaw+=Feel.side(s.id)*rc; m.kickP=(m.kickP||0)+rc*.5; m.kick=Math.min(1.4,(m.kick||0)+.55+s.rec*8);
  FX.vf.visible=!s.sil; FX.vf.scale.setScalar(rnd(.24,.36)); FX.vf.material.rotation=rnd(6); m.flT=.045; if(!s.sil){G.flash.position.copy(from);G.flash.intensity=4} Snd.shot(s.id,s.sil); Feel.fired(s,from); UI.gun(); if(g.ammo<=0) setTimeout(reload,220);
}
// ——— القنابل والدعم ———
G.nades=[];
G.nadeM=()=>{if(!G.nm){G.nm=Mats.get('plain').clone();G.nm.vertexColors=false;G.nm.color=lin(0x2f3d2f)}return G.nm};
function throwNade(a,dir,pow=15){const m=new THREE.Mesh(new THREE.SphereGeometry(.075,10,8),G.nadeM());const e=eyeOf(a);m.position.set(e.x+dir.x*.5,e.y+dir.y*.5,e.z+dir.z*.5);G.scene.add(m);G.nades.push({m,by:a,v:V3(dir.x*pow,dir.y*pow+2.6,dir.z*pow),t:2.3});Snd.click(0,900)}
function updNades(dt){for(let i=G.nades.length-1;i>=0;i--){const n=G.nades[i],p=n.m.position;n.t-=dt;n.v.y-=13*dt;const L=n.v.length()*dt;if(L>.002){const d=tmp.copy(n.v).normalize(),h=G.map.ray(p.x,p.y,p.z,d.x,d.y,d.z,L+.08);if(h.n){const q=V3(...h.n),k=n.v.dot(q);n.v.addScaledVector(q,-1.45*k);n.v.multiplyScalar(.62);if(Math.abs(k)>2)Snd.burst({type:'bandpass',f:1800,q:4,len:.05,v:.2},p)}else p.addScaledVector(n.v,dt)}p.y=Math.max(.07,p.y);if(n.t<=0){explode(p.clone(),7,135,n.by,'قنبلة');G.scene.remove(n.m);G.nades.splice(i,1)}}}
function explode(p,r,dmg,by,w){FX.boom(p);if(G.mode==='camp'){C.noise(p,60);C.blast(p,r,dmg,by)}for(const a of G.actors.slice()){if(!a.alive)continue;const c=chestOf(a),d=Math.hypot(c.x-p.x,c.y-p.y,c.z-p.z);if(d>r||!G.map.clear({x:p.x,y:p.y+.4,z:p.z},c))continue;damage(a,dmg*(1-d/r*.75)*(a===by?.45:1),by,{nade:true,w})}}
function useStreak(i){
  const m=G.me;if(!m||!m.alive||!m.have[i]||G.state!=='play')return;m.have[i]=false;const id=STREAKS[i].id;UI.toast('فُعّل: '+STREAKS[i].n);
  if(id==='radar'){G.radar=G.time+22;Snd.capture(true)}
  if(id==='strike'){const f=fwd(G.look.yaw,G.look.pitch),c=G.cam.position,h=G.map.ray(c.x,c.y,c.z,f.x,f.y,f.z,70),x=c.x+f.x*h.t,z=c.z+f.z*h.t,sx=-Math.cos(G.look.yaw),sz=Math.sin(G.look.yaw);Snd.whoosh({x,y:20,z});for(let k=0;k<6;k++)later(1.5+k*.16,()=>{const X=x+sx*(k-2.5)*3.2+rnd(-1,1),Z=z+sz*(k-2.5)*3.2+rnd(-1,1);explode(V3(X,G.map.floor(X,Z,0)+.3,Z),6.5,150,m,'غارة')})}
  if(id==='drone'){const q=new Mesher();q.cb(0,0,0,.34,.1,.4,0x2b3235).cb(0,-.08,-.1,.06,.08,.3,0x596367).ball(0,0,-.2,.05,.04,.02,0x6fd0d8,'glow');for(const x of[-1,1])for(const z of[-1,1])q.limb([x*.1,.02,z*.1],[x*.36,.06,z*.34],.02,.015,0x596367).limb([x*.36,.09,z*.34],[x*.36,.1,z*.34],.2,.2,0x8a9a98,'plain',14);const o=q.build();G.scene.add(o);G.drone={o,end:G.time+24,n:0}}
  UI.gun();
}
function useSkill(){const m=G.me;if(!m||!m.alive||G.state!=='play'||m.skT>0||G.glide||G.mode==='camp')return;const k=SKILLS[S.skill];m.skT=k.cd*(m.skK||1);m.skM=m.skT;if(S.skill==='pulse')G.pulse=G.time+6;if(S.skill==='shield')m.shield=100;if(S.skill==='heal'){m.hp=m.max;m.boost=G.time+4}Snd.tone({f:300,fe:900,len:.4,v:.16,w:'triangle'});UI.toast(k.n)}
const Q=[]; function later(t,f){Q.push({t:G.time+t,f})}

// ——— وضعيات الجسم: وقوف 0، نصف جلسة 1، انبطاح 2 ———
const room=(m,h)=>!G.map.boxes.some(b=>m.pos.x>b.x0-.3&&m.pos.x<b.x1+.3&&m.pos.z>b.z0-.3&&m.pos.z<b.z1+.3&&b.y1>m.pos.y+.6&&b.y0<m.pos.y+h);
function stance(s){const m=G.me,c=m.prone?2:m.crouch?1:0;if(s===c)return;if(s<c&&!room(m,s?1.2:1.8)){if(s===0&&c===2&&room(m,1.2))s=1;else return}m.crouch=s>0;m.prone=s===2;Snd.burst({f:s===2?420:700,len:.16,v:.12})}
// السكين: صامتة، وقاتلة من الخلف
function melee(){const m=G.me;if(!m.alive||G.glide||G.time<(m.mlT||0))return;m.mlT=G.time+.75;m.rel=0;m.ml=.28;m.swap=Math.max(m.swap,.3);Snd.burst({type:'bandpass',f:1700,q:1.2,len:.14,v:.3});
  const e=G.cam.position,f=fwd(G.look.yaw,G.look.pitch);let b=null,bd=2.3;for(const a of G.actors){if(!a.alive||!enemyOf(a,m))continue;const c=chestOf(a),x=c.x-e.x,z=c.z-e.z,d=Math.hypot(x,z);if(d<bd+(a.boss?1.5:0)&&(x*f.x+z*f.z)/(d||1)>.62*Math.cos(G.look.pitch)&&Math.abs(c.y-e.y)<2&&G.map.clear(e,c)){b=a;bd=d}}
  if(b){const back=Math.cos(angDiff(b.yaw,G.look.yaw))>.3;damage(b,b.look.bot?90:back||b.calm?400:120,m,{w:'سكين'});FX.part(chestOf(b),6,b.look.bot?0xffb060:0x9c3a26,1.6,.6)}
  else if(G.mode==='camp')C.hitWorld({x:e.x+f.x*1.3,y:1,z:e.z+f.z*1.3},m,60)}

// ——— حركة اللاعب ———
function updPlayer(dt){
  const m=G.me,L=G.look,W=G.map; const g=m.gun,s=g?g.st:null;
  m.skT=Math.max(0,(m.skT||0)-dt);
  if(!m.alive){ // كاميرا الإقصاء
    const k=G.killer; m.eye=lerp(m.eye,.4,1-Math.exp(-4*dt)); if(k&&k.alive){// تسبق الكاميرا حركة الخصم قليلًا على امتداد سرعته المرشّحة
      const e=1-Math.exp(-6*dt),kv=G.kv||(G.kv={x:0,z:0,a:null,px:0,pz:0});if(kv.a!==k){kv.a=k;kv.x=kv.z=0;kv.px=k.pos.x;kv.pz=k.pos.z}kv.x=lerp(kv.x,(k.pos.x-kv.px)/dt,e);kv.z=lerp(kv.z,(k.pos.z-kv.pz)/dt,e);kv.px=k.pos.x;kv.pz=k.pos.z;const dx=k.pos.x+clamp(kv.x*.35,-1.2,1.2)-m.pos.x,dz=k.pos.z+clamp(kv.z*.35,-1.2,1.2)-m.pos.z;L.yaw+=angDiff(Math.atan2(-dx,-dz),L.yaw)*e;L.pitch=lerp(L.pitch,Math.atan2(k.pos.y+1.2-m.pos.y-.5,Math.hypot(dx,dz)),e)}
    G.cam.position.set(m.pos.x,m.pos.y+m.eye,m.pos.z);G.cam.rotation.set(L.pitch,L.yaw,lerp(G.cam.rotation.z,RM?0:.35,1-Math.exp(-4*dt)));G.hold.visible=false;
    if(G.time>m.resp&&['tdm','dom','ffa'].includes(G.mode)) spawn(m); return;
  }
  // النظر مع مساعدة تصويب للمس
  const z=lerp(1,s?s.zoom:1,m.adsP||0),sens=S.set.sens*(m.ads?S.set.adsSens/Math.sqrt(z):1); let ax=I.lx*sens,ay=I.ly*sens; I.lx=I.ly=0; G.aim=null;
  if(I.touch||S.set.auto&&!I.locked&&I.touch){let bd=.09;const e=G.cam.position;for(const a of G.actors){if(!a.alive||!enemyOf(a,m))continue;const c=chestOf(a),dx=c.x-e.x,dy=c.y-e.y,dz=c.z-e.z,d=Math.hypot(dx,dz);if(d>60||d<.5)continue;const yy=angDiff(Math.atan2(-dx,-dz),L.yaw),pp=Math.atan2(dy,d)-L.pitch,q=Math.hypot(yy,pp);if(q<bd&&W.clear(e,c)){bd=q;G.aim={a,yy,pp,d}}}
    if(G.aim){ax*=.55;ay*=.55;const k=Math.min(1,dt*(m.ads?4.5:2.2));if(I.mx||I.my||ax||ay||I.fire){ax+=G.aim.yy*k;ay+=G.aim.pp*k*.7}}}
  L.yaw+=ax; L.pitch=clamp(L.pitch+ay,-1.5,1.5); m.yaw=L.yaw; m.pitch=L.pitch;
  if(Feel.cine(dt))return;
  const back=Math.min(m.kickP||0,dt*.09); if(!I.fire){L.pitch-=back;m.kickP=(m.kickP||0)-back} else m.kickP=Math.min(m.kickP||0,.12);
  if(G.glide){ // الهبوط
    const f=fwd(L.yaw,0),r=V3(Math.cos(L.yaw),0,-Math.sin(L.yaw)),v=tmp.set(0,0,0).addScaledVector(f,.35+I.my).addScaledVector(r,I.mx).multiplyScalar(17);
    m.vel.x=lerp(m.vel.x,v.x,dt*2);m.vel.z=lerp(m.vel.z,v.z,dt*2);m.vel.y=lerp(m.vel.y,I.crouch?-20:-10.5,dt*2);m.pos.addScaledVector(m.vel,dt);m.pos.x=clamp(m.pos.x,-W.X+2,W.X-2);m.pos.z=clamp(m.pos.z,-W.Z+2,W.Z-2);
    const fl=W.floor(m.pos.x,m.pos.z,m.pos.y,.3,.5);if(m.pos.y<=fl){m.pos.y=fl;m.vel.y=0;G.glide=false;m.air=false;m.safe=G.time+12;Snd.step(null,.4);UI.toast('ابحث عن سلاح: أنت محميّ 12 ثانية ما لم تطلق النار');UI.gun()}
    G.cam.position.set(m.pos.x,m.pos.y+EYE,m.pos.z);G.cam.rotation.set(L.pitch,L.yaw,-I.mx*.08);G.hold.visible=false;setFov(80,dt);return;
  }
  const mag=Math.min(1,Math.hypot(I.mx,I.my)); m.sprint=(I.sprint||I.touch&&I.my>.8)&&I.my>.4&&!m.ads&&!m.crouch&&!I.fire; if(I.sprint&&I.my>.4&&m.crouch&&m.slide<=0&&!m.air&&!m.ads&&!I.cb)stance(0);
  if(I.crouchTap){I.crouchTap=false;if(m.sprint&&!m.air&&m.spd>5){m.slide=.65;m.crouch=true;m.sd=fwd(L.yaw,0).clone();Snd.burst({f:900,len:.45,v:.2})}else stance(m.prone?1:m.crouch?0:1)}
  if(I.proneTap){I.proneTap=false;if(m.sprint&&!m.air&&m.spd>5){m.slide=.4;m.crouch=m.prone=true;m.sd=fwd(L.yaw,0).clone();m.vel.y=2.3;m.air=true;Snd.burst({f:600,len:.3,v:.2})}else stance(m.prone?0:2)}
  if(I.cb&&!m.prone&&m.slide<=0&&!m.air){m.cbT=(m.cbT||0)+dt;if(m.cbT>.4){m.cbT=-9;stance(2)}}else if(!I.cb)m.cbT=0;
  if(I.jump&&!m.air){m.slide=0;if(m.prone)stance(0);else{stance(0);if(!m.crouch){m.vel.y=5.3;m.air=true;Snd.step(null,.1)}}} I.jump=false;
  let sp=4.7*(s?s.mv:1.1)*(m.sprint?1.5:1)*(m.prone?.27:m.crouch?.55:1)*(m.ads?.68:1)*(m.spdK||1)*(G.time<(m.boost||0)?1.25:1);
  const f=fwd(L.yaw,0,tmp),rx=Math.cos(L.yaw),rz=-Math.sin(L.yaw); let vx=(f.x*I.my+rx*I.mx)*sp,vz=(f.z*I.my+rz*I.mx)*sp;
  if(m.slide>0){m.slide-=dt;const q=9.5*(.45+m.slide);vx=m.sd.x*q;vz=m.sd.z*q}
  const ac=Math.min(1,dt*(m.air?2.5:13)); m.vel.x=lerp(m.vel.x,vx,ac);m.vel.z=lerp(m.vel.z,vz,ac);m.vel.y-=14.5*dt;
  const h=m.prone?.55:m.crouch?1.2:1.8,ox=m.pos.x,oz=m.pos.z; m.pos.x+=m.vel.x*dt;m.pos.z+=m.vel.z*dt;W.push(m.pos,m.pos.y,h);m.pos.x=clamp(m.pos.x,-W.X+.4,W.X-.4);m.pos.z=clamp(m.pos.z,-W.Z+.4,W.Z-.4);
  m.spd=Math.hypot(m.pos.x-ox,m.pos.z-oz)/Math.max(dt,.001);
  const y0=m.pos.y; m.pos.y+=m.vel.y*dt; const fl=W.floor(m.pos.x,m.pos.z,y0);
  if(m.pos.y<=fl||(!m.air&&y0-fl<.5&&m.vel.y<=0)){if(m.air&&m.vel.y<-3){const q=-m.vel.y;Snd.step(null,.14);m.ld=RM?0:clamp((q-3)*.034,.04,.3);m.lt=0;if(q>5)Neon.splash(m.pos,q>8)}const st=fl-y0;if(Math.abs(st)>.05&&!m.air)m.stepOff=(m.stepOff||0)-st;m.pos.y=fl;m.vel.y=0;m.air=false}else m.air=true;
  if(m.vel.y>0) for(const b of W.boxes) if(m.pos.x>b.x0-.25&&m.pos.x<b.x1+.25&&m.pos.z>b.z0-.25&&m.pos.z<b.z1+.25&&b.y0>m.pos.y+1&&b.y0<m.pos.y+h+.05){m.vel.y=0;break}
  if(!m.air&&m.spd>1&&m.slide<=0||0){m.bob=(m.bob||0)+dt*m.spd*1.55;const k=Math.floor(m.bob/Math.PI);if(k!==m.bk){m.bk=k;if(m.sprint)Neon.splash(m.pos);Snd.step(null,m.prone?.012:m.crouch?.025:.07)}}
  m.stepOff=lerp(m.stepOff||0,0,Math.min(1,dt*12));if(m.ld>0){m.lt+=dt;const q=m.lt*9;m.dip=m.ld*q*Math.exp(1-q);if(q>7)m.ld=m.dip=0}
  // الميل: تنزاح الكاميرا وحدها، وتقف عند الجدار
  if(m.sprint||m.prone||m.slide>0||m.air){if(I.lean)press[I.lean<0?'leanL':'leanR']()}
  {let q=I.lean||0;const e=eyeOf(m);while(Math.abs(q)>.05&&!W.clear(e,{x:e.x+rx*q*.8,y:e.y,z:e.z+rz*q*.8}))q*=.5;if(Math.abs(q)<=.05)q=0;m.lean=lerp(m.lean||0,q,Math.min(1,dt*10));if(Math.abs(m.lean)<.002)m.lean=0}
  m.eye=lerp(m.eye,m.prone?.42:m.slide>0?.8:m.crouch?1.05:EYE,Math.min(1,dt*11));
  // السلاح
  m.ads=I.ads&&m.rel<=0&&m.swap<=0&&!m.sprint; m.adsP=clamp((m.adsP||0)+(m.ads?1:-1)*dt/(s.adsT*1.1),0,1); m.swap=Math.max(0,(m.swap||0)-dt); m.bloom=Math.max(0,(m.bloom||0)-dt*2.6);
  if(m.rel>0){m.rel-=dt;if(m.rel<=0){const n=Math.min(s.mag-g.ammo,g.res);g.ammo+=n;g.res-=n;UI.gun()}}
  G.autoHit=false; if(I.touch&&S.set.auto&&G.aim&&G.aim.d<s.rng*1.8){const e=G.cam.position,d=fwd(L.yaw,L.pitch),w=W.ray(e.x,e.y,e.z,d.x,d.y,d.z,120).t;if(rayActor(e,d,G.aim.a,w)||(s.pel&&Math.hypot(G.aim.yy,G.aim.pp)<.05)){G.autoHit=(G.ah=(G.ah||0)+dt)>.07}else G.ah=0}
  if(m.bq>0) playerFire(true); else if(I.fire||G.autoHit) playerFire(); else{I.semi=false;I.dry=false}
  if(G.time-m.hurtAt>4.5&&m.hp<m.max&&G.mode!=='br') m.hp=Math.min(m.max,m.hp+dt*34);
  // الكاميرا والسلاح الظاهر
  G.shake=Math.max(0,(G.shake||0)-dt*1.8); const sk=G.shake*G.shake*(RM?.015:.06),b=m.bob||0;m.bk2=lerp(m.bk2||0,RM||m.air||m.spd<.4?0:Math.min(1,m.spd/6),1-Math.exp(-8*dt));const bk=m.bk2*(1-m.adsP*.85);
  G.cam.position.set(m.pos.x+rx*m.lean*.55,m.pos.y-Math.abs(m.lean)*.07+m.eye+m.stepOff-(m.dip||0)+Math.abs(Math.sin(b))*.035*bk,m.pos.z+rz*m.lean*.55); G.cam.rotation.set(L.pitch-(m.dip||0)*.16+rnd(-sk,sk),L.yaw+rnd(-sk,sk),(m.slide>0?.06:0)-m.lean*.2-I.mx*.012+(m.kr||0)*.006+rnd(-sk,sk));
  // يتسع المجال بنعومة مع السرعة الفعلية
  {const q=clamp((m.spd-4.2)/3.2,0,1);m.fs=lerp(m.fs||0,RM?0:q*q*(3-2*q),1-Math.exp(-6*dt))}setFov((G.port?S.set.fov+12:S.set.fov)/lerp(1,s.zoom,m.adsP)+m.fs*10*(1-m.adsP),dt,1);
  const v=G.hold,k=m.adsP,e=k*k*(3-2*k),R=Feel.reload(G.view,m.rel>0?1-m.rel/m.relT:0)||{tilt:0,bolt:0},rs=R.tilt*.62,sw=m.swap/.45; m.kick=lerp(m.kick||0,0,Math.min(1,dt*12)); m.kr=lerp(m.kr||0,0,Math.min(1,dt*9)); m.fz=lerp(m.fz||0,clamp(m.vel.y*-.008,-.035,.05)*(m.air?1:0),Math.min(1,dt*8)); m.tl=lerp(m.tl||0,I.mx*(1-m.adsP*.6),Math.min(1,dt*7)); m.spr=lerp(m.spr||0,m.sprint?1:0,Math.min(1,dt*9)); m.lagX=lerp(m.lagX||0,clamp(-ax*2.4,-.05,.05),Math.min(1,dt*10)); m.lagY=lerp(m.lagY||0,clamp(-ay*2.4,-.05,.05),Math.min(1,dt*10));
  const scoped=s.scope&&k>.82; v.visible=!scoped; if(scoped!==m.zoomed){m.zoomed=scoped;UI.scope(scoped)}
  const hx=G.port?.095:.155,big=SECONDARY.includes(g.id)?-.02:0;
  v.position.set(lerp(hx,0,e)-rs*.075*(1-e)+Math.sin(b)*.011*bk+m.lagX*(1-e*.7)-m.spr*.03, lerp(-.175,-G.view.sightY,e)-Math.abs(Math.cos(b))*.011*bk+rs*.1-sw*.3+m.lagY*(1-e*.7)-m.spr*.035+Math.sin(G.time*1.6)*.0022*(1-e*.7)+m.fz, lerp(-.47+big,-.3+big,e)+m.kick*.042+R.bolt*.03);
  v.rotation.set(m.kick*.045*(1-e*.75)+rs*.42-sw*.7-m.spr*.2,(1-e)*.03+m.spr*.75+m.lagX*.8,rs*-.85+m.spr*.15-m.tl*.045+m.kr*.028*(1-e*.6)+R.bolt*.06);
  if(m.ml>0){m.ml-=dt;const q=Math.sin(Math.max(0,m.ml)/.28*Math.PI);v.position.z-=q*.22;v.position.x-=q*.1;v.rotation.y+=q*.9;v.rotation.z+=q*.4}
  if(m.flT>0){m.flT-=dt;if(m.flT<=0)FX.vf.visible=false}
}
function setFov(t,dt,now){const f=now?t:lerp(G.cam.fov,t,dt*6);if(Math.abs(f-G.cam.fov)>.01){G.cam.fov=f;G.cam.updateProjectionMatrix()}}

// ——— ذكاء الخصوم ———
function goalFor(a){
  const W=G.map,m=G.mode; if(m==='siege') return G.me.pos; if(m==='camp')return C.aim(a);
  if(m==='dom'){const o=G.pts.filter(p=>p.own!==a.team||p.cap&&p.capT!==a.team);const c=(o.length&&Math.random()<.85?o:G.pts).slice().sort((p,q)=>Math.hypot(p.x-a.pos.x,p.z-a.pos.z)*rnd(.6,1.4)-Math.hypot(q.x-a.pos.x,q.z-a.pos.z)*rnd(.6,1.4))[0];for(let i=0;i<8;i++){const x=c.x+rnd(-2.5,2.5),z=c.z+rnd(-2.5,2.5);if(W.free(x,z))return{x,z}}return c}
  if(m==='br'){const z=G.zone;for(let i=0;i<20;i++){const p={x:a.pos.x+rnd(-38,38),z:a.pos.z+rnd(-38,38)};if(W.free(p.x,p.z)&&Math.hypot(p.x-z.tx,p.z-z.tz)<z.tr*.85)return p}const q=rnd(6.28),r=z.tr*Math.random()*.7;return W.near(clamp(z.tx+Math.cos(q)*r,-W.X+2,W.X-2),clamp(z.tz+Math.sin(q)*r,-W.Z+2,W.Z-2))}
  const f=G.actors.filter(b=>b.alive&&enemyOf(a,b)); if(f.length&&Math.random()<.65){const b=pick(f),x=b.pos.x+rnd(-7,7),z=b.pos.z+rnd(-7,7);return W.free(x,z)?{x,z}:W.near(b.pos.x,b.pos.z)} return W.rand();
}
function updBot(a,dt){
  const W=G.map,q=a.ai,D=DIFF[S.diff],mate=a.team===0;
  a.fl0=Math.max(0,(a.fl0||0)-dt*4.5);if(!a.alive){Feel.slide(a,dt);const t=G.time-a.dead;if(a.m.real){a.root.position.copy(a.pos);if(t>3.6)a.root.position.y-=(t-3.6)*.6;if(t<2.8)poseSoldier(a.m,0,0,false,dt,false,{dead:true,back:a.fallY>0})}else if(a.boss)Mach.bossDead(a,t);else if(t<.5){const k=t/.5;a.root.rotation.x=k*k*1.5;a.root.rotation.z=a.fallY*k;a.root.position.y=a.pos.y+.12*k}else if(t>2)a.root.position.y-=dt*.5;if(t>(a.m.real?4.4:3))a.root.visible=false;
    if(['tdm','dom','ffa'].includes(G.mode)){if(G.time>Math.max(a.resp,a.dead+4))spawn(a)}else if(G.mode==='camp'&&a.team===0){if(t>8&&G.me.alive)spawn(a,C.hid(G.me.pos,6))}else if(t>4.5)removeActor(a);return}
  const mel=a.look.bot;
  // اختيار الهدف
  if(G.time>q.next){q.next=G.time+rnd(.18,.34);let b=null,bd=1e9;const e=eyeOf(a),fx=-Math.sin(a.yaw),fz=-Math.cos(a.yaw);
    const c=G.actors.filter(t=>t.alive&&enemyOf(a,t)&&G.time>t.safe-.6).map(t=>[t,Math.hypot(t.pos.x-a.pos.x,t.pos.z-a.pos.z)]).filter(t=>t[1]<(a.calm?C.sees(a,t[0]):mel?200:G.mode==='br'?(t[0].me?50:30):75)).sort((x,y)=>x[1]-y[1]).slice(0,4);
    for(const [t,d] of c){const dot=((t.pos.x-a.pos.x)*fx+(t.pos.z-a.pos.z)*fz)/(d||1);if(!mel&&dot<.2&&d>5&&t!==q.tgt&&t!==a.lastBy&&!(G.time-t.shotAt<.5&&d<28))continue;if(d<bd&&(W.clear(e,chestOf(t))||W.clear(e,eyeOf(t)))){b=t;bd=d}}
    if(a.calm){if(b){if(!C.spot(a))b=null}else a.sus=Math.max(0,(a.sus||0)-.07)}
    if(b){if(q.tgt!==b){q.tgt=b;q.see=D.react*rnd(.8,1.5)*(mate?.9:1);q.err=1}q.vis=true;q.last={x:b.pos.x,z:b.pos.z}}else{if(q.vis&&q.last){q.path=W.path(a.pos,q.last);q.i=0;q.re=G.time+4}q.vis=false;if(q.tgt&&!q.tgt.alive)q.tgt=null}}
  const t=q.tgt; let mvx=0,mvz=0,sp=0; const vis=t&&t.alive&&q.vis;
  if(mel){ // آلات الحصار
    const m=G.me,dx=m.pos.x-a.pos.x,dz=m.pos.z-a.pos.z,d=Math.hypot(dx,dz);Mach.hurt(a);a.yaw+=angDiff(Math.atan2(-dx,-dz),a.yaw)*Math.min(1,dt*7);
    const bs=mel===4?Mach.boss(a,dt,d,vis):-1;if(bs===0);
    else if(bs<0&&d<1.5*(a.scale||1)&&Math.abs(m.pos.y-a.pos.y)<1.6){if(G.time>(q.atk||0)){q.atk=G.time+.95;q.lunge=.25;damage(m,a.mdmg,a,{w:'مخالب'})}}
    else if(mel===3&&vis&&d<16&&d>3){ // القاذف يثبت على مسافة ويتحرك جانبيًا بين الطلقات
      if(G.time>q.strT){q.strT=G.time+rnd(.8,1.6);q.str=pick([-1,0,1])}mvx=-dz/d*q.str;mvz=dx/d*q.str;sp=q.str?1.6:0;if(!q.atk)q.atk=G.time+rnd(.5,1.2);if(G.time>q.atk){q.atk=G.time+rnd(1.7,2.5);Mach.bolt(a,m)}}
    else{if(d<9&&W.walk(a.pos,m.pos)){mvx=dx/d;mvz=dz/d;q.path=[]}else{if(G.time>q.re){q.re=G.time+rnd(.9,1.6);q.path=W.path(a.pos,m.pos);q.i=0}const n=q.path[q.i];if(n){const x=n.x-a.pos.x,z=n.z-a.pos.z,l=Math.hypot(x,z);if(l<.45)q.i++;else{mvx=x/l;mvz=z/l;a.yaw+=angDiff(Math.atan2(-mvx,-mvz),a.yaw)*Math.min(1,dt*6)}}}sp=bs>0?bs:a.speed;
      if((m.pos.y>.9||a.look.heavy)&&mel<3&&q.vis&&d<16&&G.time>(q.atk||0)){q.atk=G.time+rnd(1.7,2.6);const e=eyeOf(a);FX.tracer(V3(e.x,e.y-.3,e.z),V3(m.pos.x,m.pos.y+1.2,m.pos.z));Snd.tone({f:900,fe:200,len:.2,v:.3,w:'square'},a.pos);if(Math.random()<.7)damage(m,a.mdmg*.55,a,{w:'شرارة'})}}
    q.lunge=Math.max(0,(q.lunge||0)-dt);
  }else if(vis){
    const c=chestOf(t),e=eyeOf(a),dx=c.x-e.x,dz=c.z-e.z,d=Math.hypot(dx,dz),wy=Math.atan2(-dx,-dz),df=angDiff(wy,a.yaw);a.tw=df;a.yaw+=clamp(df,-dt*7,dt*7);a.pitch=lerp(a.pitch,Math.atan2(c.y-e.y,d),Math.min(1,dt*9));q.see-=dt;q.err=Math.max(.35,q.err-dt*.45);
    if(G.time>q.strT){q.strT=G.time+rnd(.5,1.4);q.str=pick([-1,1,-1,1,0]);a.crouch=d>14&&Math.random()<.25;q.fw=d>a.gun.st.rng*1.2?1:d<5?-.5:rnd(-.2,.5)}
    const s=a.gun.st,rx=Math.cos(a.yaw),rz=-Math.sin(a.yaw);mvx=rx*q.str-Math.sin(a.yaw)*q.fw;mvz=rz*q.str-Math.cos(a.yaw)*q.fw;const l=Math.hypot(mvx,mvz)||1;mvx/=l;mvz/=l;sp=(Math.abs(q.str)+Math.abs(q.fw)>.1?2.7:0)*(a.crouch?.4:1);
    if(a.relT>0){a.relT-=dt;if(a.relT<=0)a.ammo=s.mag}
    else if(q.see<=0&&Math.abs(df)<.14&&G.time>(a.next||0)&&G.time>(q.pause||0)){
      a.next=G.time+60/s.rpm*(s.auto?1:1.5);a.ammo--;q.burst++;if(q.burst>(s.auto?rnd(4,9):2)){q.burst=0;q.pause=G.time+rnd(.25,.75)}if(a.ammo<=0)a.relT=s.rel;
      a.shotAt=a.seen=G.time;const er=D.err*q.err*(mate?1.1:1)*(G.mode==='camp'&&t.me?C.heat(a):1)*(1+Math.min(1,(t.spd||0)/6)*.7)*(s.pel?.8:s.rpm<60?.4:1),dir=spreadDir(wy,Math.atan2(c.y-e.y,d),er),mz=V3(e.x+dir.x*.9+rx*.09,e.y-.32+dir.y,e.z+dir.z*.9+rz*.09);
      for(let i=0;i<(s.pel||1);i++)fireRay(a,e,i?spreadDir(wy,Math.atan2(c.y-e.y,d),er+.03):dir,s,(t.me?D.dmg*(G.mode==='br'?.75:1):G.mode==='br'?.3:mate?.5:.55)*(s.rpm<60?.6:1),i?null:mz);
      a.fl.visible=true;if(a.pos.distanceTo(G.cam.position)<25){G.flash.position.copy(mz);G.flash.intensity=3}a.fl.material.rotation=rnd(6);a.flT=.05;Snd.shot(s.id,false,a.pos);
    }
    if(!mate&&d>8&&d<24&&Math.random()<dt*.025*(S.diff+.5)) throwNade(a,V3(dx/d,.35,dz/d).normalize(),d*.62);
  }else{
    a.crouch=false;a.tw=0;if(a.relT>0){a.relT-=dt;if(a.relT<=0)a.ammo=a.gun.st.mag}else if(a.ammo<a.gun.st.mag*.4)a.relT=a.gun.st.rel;
    if(q.i>=q.path.length||G.time>q.re){const cp=G.mode==='camp';q.re=G.time+(cp?rnd(2.5,5):rnd(7,13));q.path=W.path(a.pos,goalFor(a));q.i=0;q.hold=cp?(a.team===0?Math.hypot(a.pos.x-G.me.pos.x,a.pos.z-G.me.pos.z)<6&&G.me.spd<1?G.time+rnd(.6,1.6):0:a.push&&!a.calm?0:G.time+rnd(.8,3.2)):G.mode==='dom'&&Math.random()<.5?G.time+rnd(1,4):0}
    const n=q.path[q.i];if(n&&G.time>(q.hold||0)){const x=n.x-a.pos.x,z=n.z-a.pos.z,l=Math.hypot(x,z);if(l<.5)q.i++;else{mvx=x/l;mvz=z/l;sp=a.calm?1.5:5}a.yaw+=clamp(angDiff(Math.atan2(-mvx,-mvz),a.yaw)*Math.min(1,dt*7),-dt*6,dt*6)}else if(!n)a.yaw+=Math.sin(G.time*.9+a.d)*dt;a.pitch=lerp(a.pitch,0,Math.min(1,dt*4));
  }
  if(sp){ // ابتعاد عن الزملاء مع البقاء ضمن الشبكة
    for(const b of G.actors)if(b!==a&&b.alive){const x=a.pos.x-b.pos.x,z=a.pos.z-b.pos.z,d=x*x+z*z,me=b.me&&a.team===0&&G.mode==='camp';if(d<(me?3.4:1.3)&&d>1e-4){const k=me?1.6/Math.sqrt(d):.8*(1.3-d)/Math.sqrt(d);mvx+=x*k;mvz+=z*k}}
    const x=a.pos.x+mvx*sp*dt,z=a.pos.z+mvz*sp*dt,in0=W.free(a.pos.x,a.pos.z);let mvd=true;if(!in0||W.free(x,z)){a.pos.x=x;a.pos.z=z}else if(W.free(x,a.pos.z))a.pos.x=x;else if(W.free(a.pos.x,z))a.pos.z=z;else{mvd=false;q.strT=0;q.stuck=(q.stuck||0)+dt;if(q.stuck>.5){q.stuck=0;q.re=0;const p=W.pos(W.cell(a.pos.x,a.pos.z));if(in0){a.pos.x=p.x;a.pos.z=p.z}}}
    if(mvd)q.stuck=0; a.spd=lerp(a.spd,mvd?sp:0,Math.min(1,dt*10));
    const k=Math.floor(a.m.ph/Math.PI);if(k!==a.sk0){a.sk0=k;if(mel)Mach.foot(a);else if(sp>3)Neon.splash(a.pos),Snd.step(a.pos,enemyOf(a,G.me)?.16:.06)}
  }else a.spd=lerp(a.spd,0,Math.min(1,dt*10));
  if(G.mode!=='br'&&!mel&&G.time-a.hurtAt>5)a.hp=Math.min(a.max,a.hp+dt*30);
  if(a.flT>0){a.flT-=dt;if(a.flT<=0)a.fl.visible=false}
  const y0=a.pos.y;a.pos.y=lerp(a.pos.y,W.floor(a.pos.x,a.pos.z,a.pos.y,.1),Math.min(1,dt*14));a.ld=Math.max(0,(a.ld||0)-dt*2.6);{const v=(y0-a.pos.y)/dt;if(v>3&&v<40)a.ld=Math.max(a.ld,Math.min(1,v/10))}a.root.position.copy(a.pos);a.root.rotation.set(0,a.yaw,0);a.sh.position.set(a.pos.x,a.pos.y+.035,a.pos.z);poseSoldier(a.m,a.spd,a.pitch+(q.lunge?-.5:0),a.crouch,dt,false,{aim:!!vis,reload:a.relT>0,lunge:q.lunge||0,fl:(a.fl0||0)*(a.flD||1),tw:a.tw||0,ld:a.ld});
  const show=enemyOf(a,G.me)?(G.time<(G.pulse||0)||G.time<(G.radar||0)&&G.time-a.seen<1.5||G.mode==='camp'&&(C.few||a.sus>.2)):true;a.mk.visible=show;if(show)a.mk.position.set(a.pos.x,a.pos.y+(a.crouch?1.6:2.15)*(a.scale||1),a.pos.z);
}
function updDrone(dt){const d=G.drone;if(!d)return;const m=G.me,t=G.time;if(t>d.end||!m.alive){G.scene.remove(d.o);G.drone=null;return}
  d.o.position.lerp(tmp.set(m.pos.x+Math.cos(t*.7)*2.2,m.pos.y+3+Math.sin(t*2)*.15,m.pos.z+Math.sin(t*.7)*2.2),Math.min(1,dt*4));
  if(t>d.n){d.n=t+.17;let b=null,bd=42;for(const a of G.actors)if(a.alive&&enemyOf(a,m)){const e=a.pos.distanceTo(d.o.position);if(e<bd&&G.map.clear(d.o.position,chestOf(a))){b=a;bd=e}}
    if(b){const c=chestOf(b);d.o.lookAt(2*d.o.position.x-c.x,2*d.o.position.y-c.y,2*d.o.position.z-c.z);FX.tracer(d.o.position.clone(),V3(c.x,c.y,c.z));Snd.shot('wamid',true,d.o.position);if(Math.random()<.75)damage(b,15,m,{w:'مسيّرة'})}else d.o.rotation.set(0,m.yaw,0)}}

// ——— الأطوار ———
function botLook(t){const o=Object.assign({},pick(OPERATORS));o.scarf=t===0?0x4fb3bf:0xd8402a;if(t)o.vest=pick([0x2a2826,0x33302b,0x262a2b]);if(t){o.camo=pick([[0x4a463c,0x2c2a26,0x6a6250,0x1e1d1b],[0x3a3d3e,0x232627,0x565a5a,0x181a1b]]);o.scarf=0x5a1f18}else{o.camo=[0x7c7a5e,0x4e5440,0x9b9270,0x35392c];o.scarf=0x2f6670;o.vest=pick([0x565741,0x4b5344,0x66604a])}return o}
function newBot(t,o){return newActor(Object.assign({team:t,name:G.names.pop()||'مقاتل',look:botLook(t),gunId:pick(['saqr','saqr','zair','hubub','wamid','wamid','nahl','sayl','nab','raad','mada']),att:{sight:pick(['none','dot'])},camo:pick(CAMOS.slice(0,3)).c},o))}
function startMatch(mode=S.mode,ci=0){
  const M=MODES[mode],cm=mode==='camp'&&CAMP[ci],map=cm?cm.map:S.map[mode]||M.maps[0]; clearMatch(); G.loadMap(map);
  Object.assign(G,{mode,state:'play',t:0,time:G.time+10,limit:M.time,sc:[0,0],radar:0,pulse:0,killer:null,glide:false,paused:false,shake:0,wave:0,zone:null,pts:[],ended:false});
  const cam=id=>CAMOS[S.camo[id]||0].c, slot=(id,att)=>({id,att,st:gunStats(id,att),camo:cam(id),ammo:0,res:0}), br=mode==='br';
  const eq=cm?[slot(cm.gun,Object.assign({sight:'none',muzzle:'none',mag:'none',grip:'none'},cm.att)),slot(cm.sec,Object.assign({sight:'none',muzzle:'none',mag:'none',grip:'none'},cm.satt))]:[br?null:slot(S.gun,attOf(S.gun)),slot(S.sec,attOf(S.sec))];
  const me=G.me=newActor({me:true,team:0,name:S.name||'القائد',slots:eq,have:[],slot:0,slide:0,swap:0,rel:0});
  G.names=NAMES.slice().sort(()=>Math.random()-.5);const bot=t=>newBot(t);
  if(mode==='tdm'||mode==='dom'){for(let i=0;i<4;i++)bot(0);for(let i=0;i<5;i++)bot(1)} if(mode==='ffa')for(let i=1;i<8;i++)bot(i); if(br)for(let i=1;i<=24;i++)bot(i);
  if(mode==='dom') G.pts=G.map.points.map((p,i)=>{const n='أبج'[i],g=new THREE.Mesh(new THREE.RingGeometry(3.3,3.6,40).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({color:0xf0e3c8,transparent:true,opacity:.85,depthWrite:false}));g.position.set(p.x,G.map.floor(p.x,p.z,0)+.05,p.z);const o={x:p.x,z:p.z,n,own:-1,pr:0,ring:g,mk:{}};for(const[k,c]of[[-1,'#f0e3c8'],[0,'#6fd0d8'],[1,'#ff6a4a']]){const s=marker(n,c,.055);s.position.set(p.x,2.7,p.z);G.scene.add(s);o.mk[k]=s}G.scene.add(g);return o});
  if(cm){UI.play();C.begin(ci)} else if(br) setupBR(); else for(const a of G.actors)spawn(a);
  if(mode==='siege') nextWave(); Snd.music(false); if(!cm){UI.play();UI.toast(M.d)} const t0=G.time;if(I.touch&&!S.hint){clearInterval(G.ht);G.ht=setInterval(()=>{if(G.state!=='play'||S.hint)return clearInterval(G.ht);if(G.paused||Feel.fly>0||G.time-t0<5)return;clearInterval(G.ht);S.hint=1;save();UI.toast('لتغيير أماكن الأزرار اضغط زر الترس')},500)} Feel.begin();Perf.start();G.sizePx();Gfx.warm();
}
function clearMatch(){
  C.clean();Mach.wipe();for(const a of G.actors.slice())if(a.root)removeActor(a);G.actors=[];for(const n of G.nades)G.scene.remove(n.m);G.nades=[];Q.length=0;G.boss=null;if(G.drone){G.scene.remove(G.drone.o);G.drone=null}
  for(const p of G.pts||[]){G.scene.remove(p.ring);for(const k in p.mk)G.scene.remove(p.mk[k])}for(const l of G.loot||[])G.scene.remove(l.o);G.loot=[];if(G.zm){G.scene.remove(G.zm);G.zm=null}FX.clear();if(G.view){G.hold.remove(G.view.obj);G.view=null}
}
function endMatch(win,place){
  if(G.state!=='play'||G.ended)return;G.ended=true;G.state='end';if(!Feel.slow&&(G.mode==='tdm'||G.mode==='ffa'))Feel.final();Snd.life(1,1);const m=G.me;S.st.m++;if(win){S.st.w++;mission('wins')}if(G.mode==='siege')win=G.wave>5;
  let xp=Math.round(m.score*.6+(win?300:100)+(place?Math.max(0,25-place)*22:0)),old=S.xp;const done=[];for(const q of dailyMissions())if((S.prog[q.id]||0)>=q.g&&!S.done[q.id]){S.done[q.id]=1;xp+=400;done.push(q.n)}
  S.xp+=xp;save();Snd.end(win);if(document.exitPointerLock)document.exitPointerLock();UI.end({win,place,xp,old,done});
}
function updMode(dt){
  if(G.mode==='camp')return C.tick(dt);
  G.t+=dt;const M=MODES[G.mode];G.limit-=dt;
  if(G.mode==='tdm'&&(Math.max(...G.sc)>=M.goal||G.limit<=0))return endMatch(G.sc[0]>G.sc[1]);
  if(G.mode==='ffa'){const top=G.actors.slice().sort((a,b)=>b.k-a.k)[0];if(top.k>=M.goal||G.limit<=0)return endMatch(top.me)}
  if(G.mode==='dom'){
    for(const p of G.pts){let c=[0,0],mine=false;for(const a of G.actors)if(a.alive&&Math.hypot(a.pos.x-p.x,a.pos.z-p.z)<3.6){c[a.team]++;if(a.me)mine=true}p.cap=c[0]!==c[1]&&!(c[0]&&c[1]);p.capT=c[0]>c[1]?0:1;p.mine=mine;
      if(p.cap&&p.own!==p.capT){const v=(p.capT===0?1:-1)*dt/5*Math.min(2,Math.abs(c[0]-c[1])*.5+.5);p.pr=clamp(p.pr+v,-1,1);if(p.own===0&&p.pr<=0||p.own===1&&p.pr>=0){p.own=-1}
        if(Math.abs(p.pr)>=1){p.own=p.capT;Snd.capture(p.own===0);UI.toast(p.own===0?'سيطرنا على النقطة '+p.n:'خسرنا النقطة '+p.n);for(const a of G.actors)if(a.alive&&a.team===p.own&&Math.hypot(a.pos.x-p.x,a.pos.z-p.z)<3.6){a.score+=150;if(a.me){mission('caps');UI.points(150);UI.medal('سيطرة',150)}}}}
      else if(!p.cap&&!c[0]&&!c[1]&&p.own>=0)p.pr=p.own===0?1:-1;
      p.ring.material.color=lin([0xf0e3c8,0x4fb3bf,0xe0452b][p.own+1]);for(const k in p.mk)p.mk[k].visible=+k===p.own;if(p.own>=0)G.sc[p.own]+=dt*.34}
    if(Math.max(...G.sc)>=M.goal||G.limit<=0)return endMatch(G.sc[0]>G.sc[1])}
  if(G.mode==='siege'){if(G.toSpawn>0&&G.time>G.spT&&G.actors.length<15){G.spT=G.time+.55;G.toSpawn--;const w=G.wave,a=newActor(Mach.spec(w,G.toSpawn));spawn(a);a.safe=0;if(a.boss){G.boss=a;UI.toast('الجبّار قادم: صوّب على قلبه المضيء واقفز فوق دهسته');Snd.whoosh();Mach.sStomp()}}
    if(!G.toSpawn&&!G.actors.some(a=>!a.me&&a.alive)&&!G.brk&&G.me.alive){G.brk=true;mission('waves');G.me.score+=150;Snd.capture(true);later(1.2,()=>{if(G.state==='play'&&G.me.alive)UI.upgrades()})}}
  if(G.mode==='br')updBR(dt);
}
function nextWave(){G.brk=false;G.wave++;G.toSpawn=4+G.wave*3;G.spT=G.time+2.5;const m=G.me;for(const g of m.slots)if(g){g.res=g.st.res;g.ammo=g.st.mag}m.nades=Math.max(m.nades,2);UI.toast('الموجة '+G.wave);Snd.whoosh();UI.gun()}
const UPS=[{n:'طلقات خارقة',d:'ضرر أعلى 20%',f:m=>m.dmgK=(m.dmgK||1)*1.2},{n:'صفائح إضافية',d:'صحة قصوى +30',f:m=>{m.max+=30;m.hp=m.max}},{n:'أحذية خفيفة',d:'سرعة أعلى 10%',f:m=>m.spdK=(m.spdK||1)*1.1},{n:'يد سريعة',d:'تلقيم أسرع 25%',f:m=>m.relK=(m.relK||1)*.75},{n:'امتصاص',d:'استعد 8 نقاط صحة مع كل إقصاء',f:m=>m.leech=(m.leech||0)+8},{n:'حزام قنابل',d:'أربع قنابل فورًا',f:m=>m.nades+=4},{n:'مُسرّع المهارة',d:'تعود المهارة أسرع 25%',f:m=>m.skK=(m.skK||1)*.75}];

// ——— الناجي الأخير ———
const RAR=[{n:'عادي',c:0xd9d4c8,m:1},{n:'نادر',c:0x4fb3bf,m:1.12},{n:'أسطوري',c:0xe07a3a,m:1.25}];
function setupBR(){
  const W=G.map; for(const a of G.actors)spawn(a,a.me?null:W.near(rnd(-82,82),rnd(-82,82)));for(const a of G.actors)a.safe=G.time+15; const m=G.me; m.pos.set(rnd(-30,30),95,rnd(-30,30));G.glide=true;m.air=true;m.safe=1e12;m.nades=1;
  G.zone={x:0,z:0,r:130,tx:rnd(-22,22),tz:rnd(-22,22),tr:62,ph:0,wait:32};
  const g=new THREE.CylinderGeometry(1,1,70,72,1,true),mt=new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,uniforms:{t:{value:0}},vertexShader:'varying vec2 u;varying vec3 w;void main(){u=uv;vec4 q=modelMatrix*vec4(position,1.);w=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}',fragmentShader:'varying vec2 u;varying vec3 w;uniform float t;void main(){float s=.5+.5*sin(w.y*1.4-t*3.);float a=(.5-.42*u.y)*(.55+.25*s);gl_FragColor=vec4(1.,.36,.18,a*.75);}'});
  G.zm=new THREE.Mesh(g,mt);G.zm.position.y=33;G.zm.frustumCulled=false;G.scene.add(G.zm);
  W.loot.forEach((p,i)=>{const r=Math.random();addLoot(p,r<.5||i%4===0?'gun':r<.78?'armor':'med')});
}
function addLoot(p,k,gun){
  const o=new THREE.Group(),L={x:p.x+rnd(-.2,.2),z:p.z+rnd(-.2,.2),k,o}; let col=0x5c9c6a;
  if(k==='gun'){const r=Math.random(),q=r<.55?0:r<.86?1:2,id=pick(PRIMARY),att=q?{sight:id==='mada'?'none':pick(['dot','x3','dot']),mag:q>1?'ext':'none',grip:q>1?'firm':'none'}:{};L.g=gun||{id,att,st:gunStats(id,att),camo:RAR[q].c===0xd9d4c8?0x3b4448:RAR[q].c,mul:RAR[q].m,rq:q};if(!gun){L.g.ammo=L.g.st.mag;L.g.res=Math.round(L.g.st.res*.6)}const b=buildGun(L.g.id,L.g.att,L.g.camo).obj;b.scale.setScalar(1.5);b.rotation.z=.4;o.add(b);col=RAR[L.g.rq||0].c}
  else{const m=new Mesher();if(k==='armor'){col=0x4fb3bf;m.cb(0,0,0,.4,.46,.12,0x2f4f66).cb(0,0,.07,.28,.3,.03,0x4fb3bf)}else m.cb(0,0,0,.46,.32,.2,0xf0e6d2).cb(0,0,.105,.06,.2,.01,0xc4472b).cb(0,0,.105,.2,.06,.01,0xc4472b);o.add(m.build())}
  const beam=new THREE.Mesh(new THREE.CylinderGeometry(.05,.16,1.7,8,1,true),new THREE.MeshBasicMaterial({color:lin(col),transparent:true,opacity:.35,depthWrite:false,blending:THREE.AdditiveBlending}));beam.position.y=.2;o.add(beam);o.position.set(L.x,.75,L.z);G.scene.add(o);G.loot.push(L);
}
function dropLoot(p){addLoot(p,pick(['gun','armor','med','gun']))}
function takeLoot(){const l=G.near,m=G.me;if(!l||!m.alive)return;const at=G.mode==='camp'?m.slot:0,old=m.slots[at];m.slots[at]=l.g;if(old)addLoot({x:m.pos.x,z:m.pos.z},'gun',old);G.scene.remove(l.o);G.loot.splice(G.loot.indexOf(l),1);G.near=null;setSlot(at);UI.prompt(null)}
function updBR(dt){
  const z=G.zone,m=G.me; if(G.glide&&z.ph===0)z.wait=Math.max(z.wait,26);
  if(z.wait>0){z.wait-=dt;if(z.wait<=0){z.sr=z.r;z.sx=z.x;z.sz=z.z;z.q=0;UI.toast('المنطقة الآمنة تنكمش');Snd.capture(false)}}
  else{z.q=Math.min(1,z.q+dt/[26,20,16,14,14,14][z.ph]);z.r=lerp(z.sr,z.tr,z.q);z.x=lerp(z.sx,z.tx,z.q);z.z=lerp(z.sz,z.tz,z.q);if(z.q>=1&&z.ph<5){z.ph++;z.wait=[0,24,20,16,12,10][z.ph];const n=[0,36,20,10,4,.5][z.ph],a=rnd(6.28),k=(z.r-n)*.7*Math.random();z.tr=n;z.tx=z.x+Math.cos(a)*k;z.tz=z.z+Math.sin(a)*k}}
  G.zm.position.x=z.x;G.zm.position.z=z.z;G.zm.scale.set(z.r,1,z.r);G.zm.material.uniforms.t.value=G.time;
  G.zd=(G.zd||0)+dt;if(G.zd>.5){for(const a of G.actors.slice())if(a.alive&&!(a.me&&G.glide)){const out=Math.hypot(a.pos.x-z.x,a.pos.z-z.z)>z.r;a.out=out;if(out){const x=[2,3,4,6,8,12][z.ph]*G.zd;a.hp-=x;if(a.me)a.hurtAt=G.time;if(a.hp<=0)kill(a,null,{w:'المنطقة'})}}G.zd=0}
  let n=null,nd=1.9;for(let i=G.loot.length-1;i>=0;i--){const l=G.loot[i],d=Math.hypot(l.x-m.pos.x,l.z-m.pos.z);l.o.visible=d<70;if(d<40)l.o.rotation.y+=dt*1.2;if(d>1.9||!m.alive||G.glide||m.pos.y>1.6)continue;
    if(l.k==='gun'){if(!m.slots[0]){G.near=l;takeLoot();continue}if(d<nd){nd=d;n=l}}
    else if(l.k==='armor'&&m.armor<100||l.k==='med'&&m.hp<m.max){if(l.k==='armor'){m.armor=Math.min(100,m.armor+50);m.nades=Math.min(3,m.nades+1);UI.toast('درع +50 وقنبلة')}else{m.hp=Math.min(m.max,m.hp+60);UI.toast('حقيبة إسعاف')}for(const g of m.slots)if(g)g.res=Math.min(g.st.res,g.res+g.st.mag);Snd.ui();G.scene.remove(l.o);G.loot.splice(i,1);UI.gun()}}
  if(n!==G.near){G.near=n;UI.prompt(n?`التقاط ${n.g.st.n} (${RAR[n.g.rq||0].n})`:null)}
}

// ——— الردهة ثلاثية الأبعاد ———
G.lobby=function(){
  clearMatch(); Snd.life(1,9); Feel.skip(); Feel.slow=0; G.loadMap('harbor@rainy'); G.state='lobby'; G.hold.visible=true; G.hold.rotation.set(0,0,0); G.showOp(); G.map.group.updateMatrixWorld(); UI.lobby();
};
G.showOp=function(){
  if(G.op3){G.scene.remove(G.op3.root);if(G.op3.real)Sol.free(G.op3)}const o=OPERATORS.find(o=>o.id===S.op),m=G.op3=buildSoldier(o,S.gun,attOf(S.gun),CAMOS[S.camo[S.gun]||0].c),L=G.map.lobby;m.root.position.set(L[0],0,L[2]);m.root.rotation.y=Math.PI+.42;m.root.traverse(q=>{if(q.isMesh){q.castShadow=q.receiveShadow=true}});G.scene.add(m.root);
  if(!G.fill){G.fill=new THREE.DirectionalLight(lin(0xffd9b8),1.1);G.fill.position.set(-20,8,30);G.scene.add(G.fill,G.fill.target);G.fill.target.position.set(-29,1,17)}
};
G.showGun=function(id){if(G.view)G.hold.remove(G.view.obj);G.view=buildGun(id,attOf(id),CAMOS[S.camo[id]||0].c);const g=G.view.obj;g.position.set(0,-.03,SECONDARY.includes(id)?.03:.09);G.hold.add(g)};
function lobbyFrame(dt){
  const L=G.map.lobby,t=G.time,gun=UI.tab==='gun',c=G.cam,P=G.port; G.op3.root.visible=!gun; poseSoldier(G.op3,0,-.12,false,dt,false,{}); if(G.op3.head)G.op3.head.rotation.y=Math.sin(t*.35)*.22;
  c.position.set(L[0]+.55+Math.sin(t*.2)*.1,1.42,L[2]+(P?4.3:3.5)); c.rotation.set(-.075,.12+Math.sin(t*.2)*.02,0); setFov(P?46:42,dt,1);
  const w=G.w,h=G.h,fr=P?w:UI.free||w*.5,ox=P?0:(w-fr)/2,oy=P?h*.24:0; c.setViewOffset(w,h,ox,oy,w,h);
  G.hold.visible=gun; if(gun){const z=G.view&&S.gun?1:1;G.vc.setViewOffset(w,h,ox,oy,w,h);G.hold.position.set(0,.0,P?-1.35:-1.12);G.hold.rotation.set(.12,Math.PI/2+.35+Math.sin(t*.45)*.5,0)}
}
// ——— الحلقة الرئيسية ———
let last=0,lp=0;
G.frame=function(now){
  requestAnimationFrame(G.frame); if(G.state!=='boot'){Pad.poll(Math.min(.25,(now-lp)/1000||0))}lp=now; if(Perf.skip(now))return;
  const raw=Math.min(.25,(now-last)/1000||0); last=now; let dt=Math.min(.05,raw);
  if(G.state==='boot') return;
  Perf.tick(raw);
  dt=Feel.time(raw,dt); if(G.paused) dt=0; G.time+=dt;
  if(G.state==='lobby') lobbyFrame(dt);
  else{ if(G.cam.view&&G.cam.view.enabled){G.cam.clearViewOffset();G.vc.clearViewOffset()}
    if(G.op3){G.op3.root.visible=false} if(G.fill)G.fill.visible=false;
    if(dt>0){pollKeys(dt);if(G.state==='play'){updPlayer(dt);updMode(dt)}for(const a of G.actors.slice())if(!a.me&&(G.state==='play'||!a.alive))updBot(a,dt);updNades(dt);updDrone(dt);for(let i=Q.length-1;i>=0;i--)if(Q[i]&&G.time>=Q[i].t){const f=Q[i].f;Q.splice(i,1);f()}UI.hud(dt)} }
  if(G.state==='lobby'&&G.fill)G.fill.visible=true;
  FX.update(dt); Feel.step(dt); G.map.tick(G.time,dt); Mach.step(dt); Yard.step(dt); Mach.stepRings(dt); Mach.tanks(G.time,dt); Mach.bossBar(); Weather.step(G.time,dt); if(G.map.sea)G.map.sea.material.uniforms.t.value=G.time; G.map.dome.position.copy(G.cam.position);
  Day.step(G.time,dt); Day.expose(G.map,dt); G.map.dome.material.uniforms.t.value=G.time; Neon.step(G.time,dt); G.dt=dt?raw:0; G.flash.intensity=Math.max(0,G.flash.intensity-raw*60); Gfx.render();
};
