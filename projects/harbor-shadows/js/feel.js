'use strict';
// الإحساس بالقتال: ظروف فارغة، دخان الفوهة، أثر الرصاص حسب المادة، ارتداد السلاح، ضغط النيران، ومشهد البداية
const Feel={
  N:28,i:0,sh:[],heat:0,sup:0,fly:0,slow:0,wisp:0,rn:0,
  // مادة السطح ← نوع الأثر
  kind(m){return !m?this.ground():/crate|wood/.test(m)?'wood':/metal|cont|corr|steel|rust|ship|gun/.test(m)?'metal':/sand/.test(m)?'sand':/glass|window|room/.test(m)?'glass':'stone'},
  ground(){const id=G.map?G.map.id:'';return /souk|island/.test(id)?'sand':'stone'},
  init(){
    const g=new THREE.CylinderGeometry(.0055,.0055,.034,I.touch?6:9).rotateX(Math.PI/2),m=this.shM=new THREE.MeshStandardMaterial({color:0xffffff,metalness:.9,roughness:.28,envMapIntensity:1.6});
    const q=this.mesh=new THREE.InstancedMesh(g,m,this.N);q.frustumCulled=false;q.castShadow=false;q.receiveShadow=true;this.O=new THREE.Object3D();this.O.scale.setScalar(0);this.O.updateMatrix();
    for(let i=0;i<this.N;i++){this.sh.push({l:0,p:V3(0,-9,0),v:V3(0,0,0),r:V3(0,0,0),w:V3(0,0,0),s:1});q.setMatrixAt(i,this.O.matrix);q.setColorAt(i,lin(0xd9a441))}G.scene.add(q);
    // غبار عالق في الهواء للأماكن الجافة
    const n=this.dn=I.touch?60:150,P=this.dp=new Float32Array(n*3),A=this.da=new Float32Array(n);this.dw=new Float32Array(n);for(let i=0;i<n;i++)P.set([rnd(-9,9),rnd(0,4.5),rnd(-9,9)],i*3);
    const b=new THREE.BufferGeometry();b.setAttribute('position',new THREE.BufferAttribute(P,3));b.setAttribute('a',new THREE.BufferAttribute(A,1));this.dust=new THREE.Points(b,new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{c:{value:new THREE.Color()},h:{value:400}},vertexShader:'attribute float a;varying float k;uniform float h;void main(){vec4 p=modelViewMatrix*vec4(position,1.);float d=-p.z;k=a*smoothstep(.5,1.4,d)*smoothstep(13.,7.,d);gl_PointSize=clamp(h*.02/max(d,.1),1.5,9.);gl_Position=projectionMatrix*p;}',fragmentShader:'uniform vec3 c;varying float k;void main(){vec2 q=gl_PointCoord*2.-1.;float r=1.-dot(q,q);if(r<=0.||k<.01)discard;gl_FragColor=vec4(c,r*r*k*.6);}'}));this.dust.frustumCulled=false;this.dust.layers.set(1);G.scene.add(this.dust);
  },
  // ظرف فارغ يقفز يمين السلاح ويرتد عن الأرض
  shell(st){
    if(['mitraqa','qaws'].includes(st.id))return;const i=this.i=(this.i+1)%this.N,s=this.sh[i],Y=G.look.yaw,P=G.look.pitch,f=fwd(Y,P),c=G.cam.position,k=G.me.adsP||0,rx=Math.cos(Y),rz=-Math.sin(Y),sd=lerp(.19,.05,k);
    s.p.set(c.x+f.x*.55+rx*sd,c.y+f.y*.55-lerp(.15,.07,k),c.z+f.z*.55+rz*sd);const a=rnd(1.5,2.4);s.v.set(rx*a+G.me.vel.x-f.x*.4,rnd(1.3,2.1),rz*a+G.me.vel.z-f.z*.4);s.r.set(rnd(6),Y,rnd(6));s.w.set(rnd(-22,22),rnd(-14,14),rnd(-22,22));
    s.l=2.6;s.b=0;s.s=st.pel?1.5:st.dmg>60?1.35:SECONDARY.includes(st.id)?.6:.78;this.mesh.setColorAt(i,lin(st.pel?0xb8321f:0xd9a441));this.mesh.instanceColor.needsUpdate=true},
  fired(s,from){
    this.shell(s);this.heat=Math.min(1.6,this.heat+(s.rpm<120?.5:.13));this.mz=from.clone();this.rn=G.time-(G.me.lastS||0)<.35?this.rn+1:0;G.me.lastS=G.time;
    if(!s.sil&&Math.random()<.6)FX.puff(from,.05,.42,.35,0xb9b4ab,false,.35);G.me.kr=(G.me.kr||0)+rnd(-1,1)*Math.min(1.4,.5+s.rec*10)},
  // مسار ارتداد ثابت لكل سلاح يمكن للاعب أن يتعلمه، مع قليل من العشوائية
  side(id){const h=id.charCodeAt(0)*7+id.length*13;return Math.sin(this.rn*.42+h)*.42+Math.sin(this.rn*.17+h*2)*.25+rnd(-.14,.14)},
  impact(p,n,mat){
    const k=this.kind(mat),d=this.dist(p),near=d<28;
    if(k==='metal'){FX.part(p,near?9:4,0xffc46a,3.4,1.2,2.4);FX.puff(p,.05,.22,.07,0xffd9a0,true);FX.puff(p,.05,.25,.25,0x8c8a86,false,.3)}
    else if(k==='wood'){FX.part(p,near?8:4,0x9a7446,1.8,1);FX.puff(p,.08,.4,.4,0xb79a72,false,.3)}
    else if(k==='sand'){FX.part(p,near?8:4,0xc7a877,1.4,2);FX.puff(p,.12,.85,.6,0xd6bb8e,false,1.1)}
    else if(k==='glass'){FX.part(p,near?10:5,0xcfe9ee,2.2,1,1.4)}
    else{FX.part(p,near?7:3,0xa39c90,1.9,1.1);FX.puff(p,.1,.6,.5,0xb7b0a4,false,.5)}
    FX.decal(p,n,k==='metal'?.11:k==='wood'?.13:k==='sand'?.3:.2);if(d<34)Snd.ricochet(k,p)},
  dist(p){const c=G.cam.position;return Math.hypot(p.x-c.x,p.y-c.y,p.z-c.z)},
  // رصاصة خصم مرّت قرب الرأس: فرقعة وضغط على الشاشة
  whiz(o,p){const m=G.me;if(!m||!m.alive)return;const c=G.cam.position,x=p.x-o.x,y=p.y-o.y,z=p.z-o.z,L=x*x+y*y+z*z,t=((c.x-o.x)*x+(c.y-o.y)*y+(c.z-o.z)*z)/(L||1);if(t<.04||t>1)return;
    const q=V3(o.x+x*t,o.y+y*t,o.z+z*t),d=q.distanceTo(c);if(d>1.7)return;this.sup=Math.min(1,this.sup+.3*(1-d/2.2));if(G.time-(this.wz||0)>.07){this.wz=G.time;Snd.crack(q)}},
  boom(p){const d=this.dist(p);if(d<9){this.sup=1;Snd.ring(1-d/9)}},
  hurt(t,by,dmg,o){if(t.me){G.me.kr=(G.me.kr||0)+rnd(-1,1)*Math.min(2,dmg*.06);return}if(!by)return;t.fl0=Math.min(1,(t.fl0||0)+.35+dmg*.006);t.flD=Math.random()<.5?-1:1},
  // يسقط الجندي بعيدًا عن مصدر الضربة ويندفع معها
  fall(t,by,o){if(!by||by===t||t.boss)return;const x=t.pos.x-by.pos.x,z=t.pos.z-by.pos.z,l=Math.hypot(x,z)||1,fr=(-Math.sin(t.yaw)*-x-Math.cos(t.yaw)*-z)/l;t.fallY=(fr>0?1:-1)*(.2+Math.random()*.4);const w=o.nade?4.2:o.pel?2.8:o.head?.6:1.1;t.kx=x/l*w;t.kz=z/l*w},
  slide(t,dt){if(!t.kx&&!t.kz)return;const x=t.pos.x+t.kx*dt,z=t.pos.z+t.kz*dt;if(G.map.free(x,z)){t.pos.x=x;t.pos.z=z}const k=Math.exp(-dt*5);t.kx*=k;t.kz*=k;if(Math.abs(t.kx)+Math.abs(t.kz)<.05)t.kx=t.kz=0},
  // ——— مشهد البداية: تنزل الكاميرا من فوق الساحة إلى عين اللاعب، وأي لمسة تتخطاه ———
  begin(){this.sup=this.heat=this.slow=0;this.fly=['tdm','dom','ffa','siege'].includes(G.mode)?2.4:0;this.f0=this.fly;for(const s of this.sh)s.l=0;document.body.classList.toggle('fly',this.fly>0);
    if(this.fly){$('ttl').innerHTML=`<b>${MAPS[G.map.id]||''}</b><span>${MODES[G.mode].n}</span>`;const m=G.me;for(const a of G.actors)a.safe=Math.max(a.safe||0,G.time+this.fly+.8);// شعاع من اللاعب إلى موضع الكاميرا: تقترب قبل أي عائق
      const o=V3(m.pos.x,m.pos.y+EYE,m.pos.z),q=V3(Math.sin(m.yaw)*15,13-EYE,Math.cos(m.yaw)*15),l=q.length();q.multiplyScalar(1/l);const t=G.map.ray(o.x,o.y,o.z,q.x,q.y,q.z,l).t;this.go0=o.addScaledVector(q,Math.max(.5,Math.min(l,t-.5)))}},
  skip(){this.fly=0;document.body.classList.remove('fly')},
  cine(dt){
    if(this.fly<=0)return false;if(I.fire||I.ads||I.jump||I.mx||I.my||Math.abs(I.lx)+Math.abs(I.ly)>.05){this.skip();return false}
    this.fly-=dt;if(this.fly<=0){this.skip();return false}const k=1-this.fly/this.f0,e=1-Math.pow(1-k,3),m=G.me,c=G.cam,Y=G.look.yaw;
    c.position.lerpVectors(this.go0,tmp.set(m.pos.x,m.pos.y+m.eye,m.pos.z),e);c.rotation.set(lerp(-.62,G.look.pitch,e),Y+(1-e)*.35,0);G.hold.visible=k>.93;return true},
  // إقصاء الحسم بالحركة البطيئة
  final(){this.slow=1.25;Snd.slow()},
  time(raw,dt){if(this.slow>0){this.slow-=raw;return dt*(this.slow>.35?.22:.22+(.35-this.slow)*2.2)}return dt},
  step(dt){
    const m=G.me,W=G.map,play=G.state==='play';if(!W)return;
    this.sup=Math.max(0,this.sup-dt*.9);const h0=this.heat;this.heat=Math.max(0,this.heat-dt*.55);
    if(play&&m&&h0>.45&&G.time-(m.lastS||0)>.12&&m.alive&&(this.wisp-=dt)<0){this.wisp=.09;const f=fwd(G.look.yaw,G.look.pitch),c=G.cam.position,k=1-(m.adsP||0);FX.puff(V3(c.x+f.x*.95+Math.cos(G.look.yaw)*.13*k,c.y+f.y*.95-.06-.05*k,c.z+f.z*.95-Math.sin(G.look.yaw)*.13*k),.03,.3,.75,0xa9a6a0,false,.5)}
    let any=false;for(let i=0;i<this.N;i++){const s=this.sh[i];if(s.l<=0){if(s.on){s.on=false;this.O.scale.setScalar(0);this.O.updateMatrix();this.mesh.setMatrixAt(i,this.O.matrix);any=true}continue}
      any=s.on=true;s.l-=dt;if(!s.st){s.v.y-=9.8*dt;s.p.addScaledVector(s.v,dt);s.r.addScaledVector(s.w,dt);const y=W.floor(s.p.x,s.p.z,s.p.y,0,.05)+.006;if(s.p.y<y){s.p.y=y;if(!s.b)Snd.shellHit(s.p,s.s);s.b++;s.v.y=Math.abs(s.v.y)*.34;s.v.x*=.55;s.v.z*=.55;s.w.multiplyScalar(.5);if(s.b>3){s.st=true;s.r.x=s.r.z=0}}}
      if(s.l<=0)s.st=false;const O=this.O;O.position.copy(s.p);O.rotation.set(s.r.x,s.r.y,s.r.z);O.scale.setScalar(s.s*Math.min(1,s.l*4));O.updateMatrix();this.mesh.setMatrixAt(i,O.matrix)}
    if(any)this.mesh.instanceMatrix.needsUpdate=true;this.mesh.visible=any;
    // ذرات الغبار تُرى داخل حزم الضوء وحدها: شمس تدخل بين الظلال، أو مخروط مصباح ليلًا
    const dry=!W.theme.rain&&S.set.q>0&&!(I.touch&&S.set.q<2);this.dust.visible=dry;if(dry){const c=G.cam.position,P=this.dp,t=G.time,L=W.L,u=this.dust.material.uniforms;u.h.value=G.h*G.pr;u.c.value.copy(L.nt>.5?u.c.value.setRGB(1,.72,.42):L.sun).multiplyScalar(L.nt>.5?1:Math.min(1.4,L.I*.6));
      for(let i=0;i<this.dn;i++){const j=i*3;P[j]+=dt*(.22+Math.sin(t*.5+i)*.12);P[j+1]+=dt*Math.sin(t*.7+i*1.7)*.09;P[j+2]+=dt*Math.cos(t*.4+i)*.12;
        for(let q=0;q<2;q++){const a=q?2:0,o=q?c.z:c.x;if(P[j+a]-o>9)P[j+a]-=18;else if(P[j+a]-o<-9)P[j+a]+=18}if(P[j+1]-c.y>3)P[j+1]-=5;else if(P[j+1]-c.y<-2)P[j+1]+=5;
        if((i+Gfx.fr)%18===0){const x=P[j],y=P[j+1],z=P[j+2];let k=0;if(y>.05){if(L.nt>.5){for(const l of W.lamps||[]){const e=l[1]-y;if(e>0&&Math.hypot(x-l[0],z-l[2])<.2+e*.56)k=1}}else if(L.I>.1&&W.gi){const g=W.gi,a=clamp((x/W.gX*.5+.5)*g.w|0,0,g.w-1),b=clamp((z/W.gZ*.5+.5)*g.h|0,0,g.h-1);if(g.d[(b*g.w+a)*4+3]<215&&Day.lit(W,x,y,z))k=1}}this.dw[i]=k}
        this.da[i]+=(this.dw[i]-this.da[i])*Math.min(1,dt*5)}
      const g=this.dust.geometry.attributes;g.position.needsUpdate=g.a.needsUpdate=true}
    if(play&&!G.paused&&m){Snd.life(m.alive?m.hp/m.max:1,dt);if((this.am=(this.am===undefined?5:this.am)-dt)<0){this.am=rnd(5,13);Snd.distant()}}
  },
  // إعادة التلقيم: يخرج المخزن مع اليد اليسرى، يعود مخزن جديد، ثم يُسحب المغلاق
  reload(v,k){
    if(!v)return;const M=v.mag,L=v.left;const ph=(a,b)=>clamp((k-a)/(b-a),0,1),E=x=>x*x*(3-2*x),out=E(ph(.16,.34))-E(ph(.44,.66)),grab=E(ph(.04,.16))-E(ph(.68,.8)),bolt=Math.sin(ph(.8,.95)*Math.PI);
    if(M){M.position.set(-.03*out,-.34*out,.05*out);M.rotation.x=-.35*out;M.visible=!(k>.34&&k<.44)}
    if(L){const o=L.userData.o||(L.userData.o=L.position.clone()),z=v.magZ===undefined?0:v.magZ-(v.hand===null?0:v.hand)+.02;L.position.set(o.x-.02*out,o.y-.05*grab-.32*out,o.z+z*grab+.05*out)}
    return{tilt:grab,bolt}}
};
