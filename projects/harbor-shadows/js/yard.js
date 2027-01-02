'use strict';
// مركبات المشهد: شاحنة الرصيف بعجلات وتعليق وأضواء، وقارب يترك أثرًا في الماء
const Yard={
  // ——— مسار مستطيل بأركان دائرية خارج سور المرفأ ———
  lane(X,Z,r){const P=[],c=[[X-r,Z-r,0],[-X+r,Z-r,1.5708],[-X+r,-Z+r,3.1416],[X-r,-Z+r,4.7124]],seg=[];for(let i=0;i<4;i++){const[a,b,t]=c[i],[a2,b2,t2]=c[(i+1)%4],e=t+1.5708,sx=a+Math.cos(e)*r,sz=b+Math.sin(e)*r,ex=a2+Math.cos(t2)*r,ez=b2+Math.sin(t2)*r,L=Math.hypot(ex-sx,ez-sz);seg.push({c:1,x:a,z:b,t,l:1.5708*r},{x:sx,z:sz,dx:(ex-sx)/L,dz:(ez-sz)/L,l:L})}
    const len=seg.reduce((s,q)=>s+q.l,0);return{seg,len,r,corners:c.map(([x,z,a])=>({x,z,a,r})),at(s,o){s=(s%len+len)%len;for(const q of seg){if(s<q.l){if(q.c){const a=q.t+s/r;o.x=q.x+Math.cos(a)*r;o.z=q.z+Math.sin(a)*r;o.hx=-Math.sin(a);o.hz=Math.cos(a);o.k=1/r;o.rest=q.l-s}else{o.x=q.x+q.dx*s;o.z=q.z+q.dz*s;o.hx=q.dx;o.hz=q.dz;o.k=0;o.rest=q.l-s}return o}s-=q.l}return o}}},
  R:.5,STROKE:.16,AX:[2.35,-1.5,-2.75],TW:.98,
  // غطاءا كوابل على المسار: نتوءان صغيران يختبران التعليق
  bump(x,z){let h=0;for(const q of[-13,13]){const d=Math.abs(x-q);if(d<.55&&Math.abs(z)>30)h=Math.max(h,.085*(1-(d/.55)**2))}return h},
  body(l){const m=new Mesher(),P=0xd98a2b,D=0x2b3235;if(l===2){m.cb(2.1,1.75,0,1.9,2.1,2.3,P,'paint').cb(-1.3,1.9,0,4.9,2.3,2.4,0x3f666a,'metal').cb(0,.85,0,7,.3,1.1,D,'paint');return m}
    m.cb(0,.86,0,7,.26,.9,D,'paint').cb(2.35,1.35,0,1.7,.9,2.25,P,'paint').cb(2.15,2.25,0,1.35,1,2.15,P,'paint').cb(2.1,2.82,0,1.25,.16,2,P,'paint').cb(3.24,1.02,0,.16,.34,2.3,D,'paint').box(2.825,1.9,-.9,2.86,2.62,.9,'glass',0x1c2a30,0);for(const s of[-1,1])m.box(1.6,1.95,s*1.08-.02,2.6,2.6,s*1.08+.02,'glass',0x1c2a30,0).cb(3.23,1.28,s*.82,.06,.2,.34,0xfff0cf,'glow');
    m.cb(-1.3,1.08,0,5,.16,2.35,D,'paint').cb(-1.3,2.15,0,4.7,2,2.3,0x3f666a,'metal');if(l)return m;
    for(const s of[-1,1]){m.cb(2.9,2.2,s*1.28,.12,.4,.22,D,'paint').limb([2.8,2.4,s*1.05],[2.9,2.3,s*1.26],.02,.02,D,'plain',5).cb(.35,.75,s*.85,.9,.4,.4,0x8f9496,'steel').cb(-.5,.98,s*1.12,.4,.05,.1,0xff8a20,'glow');for(const a of this.AX)m.cb(a,1.06,s*1,1.15,.06,.42,D,'paint')}
    m.limb([1.25,1.2,-.9],[1.25,3.25,-.9],.07,.07,0x8f9496,'steel',10).cb(3.3,1.35,0,.05,.4,1.1,0x15181a,'plain');for(let i=0;i<4;i++)m.cb(3.33,1.22+i*.09,0,.03,.03,1.05,0x8f9496,'steel');for(let i=0;i<6;i++)for(const s of[-1,1])m.cb(-3.3+i*.8,2.15,s*1.17,.06,1.9,.05,0x35585c,'metal');return m},
  truck(W){
    const q=this.T={W,s:20,v:0,a:0,g:new THREE.Group(),ch:new THREE.Group(),lod:-1,roll:0,pit:0,rv:0,pv:0,ro:0,o:{},w:[],y:[0,0,0,0,0,0],yv:[0,0,0,0,0,0],tr:[],ti:0,pd:1e9,pn:6,br:0};
    q.L=[0,1,2].map(l=>{const g=this.body(l).build(true);g.visible=false;q.ch.add(g);return g});q.g.add(q.ch);
    // العجلات: محور توجيه منفصل فوق كل عجلة أمامية، والدوران حول محورها هي
    const m=new Mesher(),R=this.R;m.limb([0,0,-.17],[0,0,.17],R,R,0x1d1d1d,'rubber',20).limb([0,0,.168],[0,0,.185],.3,.28,0x8a8d8e,'rubber',14);for(let i=0;i<5;i++)m.cb(Math.cos(i*1.257)*.17,Math.sin(i*1.257)*.17,.19,.09,.09,.03,0x2b3235,'rubber');const src=m.build(true);
    for(let i=0;i<6;i++){const ax=i>>1,s=i%2?1:-1,pv=new THREE.Group(),wh=src.clone();pv.position.set(this.AX[ax],R,s*this.TW);if(s<0)wh.rotation.y=Math.PI;const sp=new THREE.Group();sp.add(wh);pv.add(sp);q.g.add(pv);q.w.push({pv,sp,s,ax})}
    q.tail=new THREE.MeshBasicMaterial({color:0xffffff});q.tl=new THREE.Mesh(new THREE.BoxGeometry(.05,.16,1),q.tail);for(const s of[-1,1]){const t=new THREE.Mesh(new THREE.BoxGeometry(.06,.16,.34),q.tail);t.position.set(-3.66,1.05,s*.95);q.ch.add(t)}
    // ضوءا المقدمة: بقعة ملقاة على الأرض بطول 45 مترًا وحواف ناعمة، لا تدخل الساحة
    if(W.can){const g=new THREE.PlaneGeometry(45,15,1,1).rotateX(-Math.PI/2).translate(22.5,0,0);q.hl=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-3,blending:THREE.CustomBlending,blendSrc:THREE.DstColorFactor,blendDst:THREE.OneFactor,uniforms:{k:{value:1},b:{value:new THREE.Vector2(W.X+.1,W.Z+.1)}},vertexShader:'varying vec3 w;varying vec2 p;void main(){p=position.xz;vec4 q=modelMatrix*vec4(position,1.);w=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}',
      fragmentShader:'varying vec3 w;varying vec2 p;uniform float k;uniform vec2 b;void main(){if(abs(w.x)<b.x&&abs(w.z)<b.y)discard;float a=0.;for(int i=0;i<2;i++){float z=p.y-(float(i)*1.64-.82),h=.35+p.x*.16;a+=exp(-z*z/(h*h)*1.6);}float d=p.x/45.;gl_FragColor=vec4(vec3(1.,.92,.74)*a*k*5.*smoothstep(0.,.05,d)*pow(1.-d,1.7),1.);}'}));q.hl.position.set(3.4,.035,0);q.hl.renderOrder=4;q.g.add(q.hl);
      q.bm=[-1,1].map(s=>{const b=new THREE.Mesh(Mach.cone(),Mach.beam(1));b.rotation.set(0,Math.PI,-.045);b.position.set(3.3,1.28,s*.82);q.ch.add(b);return b})}
    // مسبار بيئة صغير: وجه واحد كل إطار بعد قطع مسافة، والشاحنة مخفية أثناء الالتقاط
    if(S.set.q>1&&!I.touch){q.rt=new THREE.WebGLCubeRenderTarget(32,{format:THREE.RGBAFormat,type:THREE.HalfFloatType,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter});q.cc=new THREE.CubeCamera(.5,300,q.rt);q.cc.children.forEach(c=>c.layers.set(2));for(const o of[W.dome,W.sun,W.hemi])o.layers.enable(2);for(const o of W.group.children)o.traverse(m=>{if(m.isMesh&&!m.isInstancedMesh&&m.material.isMeshStandardMaterial&&m.geometry.attributes.position.count>3000&&m.layers.mask&1)m.layers.enable(2)})}
    W.group.add(q.g);this.drive(q,.01)},
  drive(q,dt){
    const L=q.W.lane,o=L.at(q.s,q.o),nx=q.n||(q.n={});L.at(q.s+7+q.v*q.v/5.2,nx);const wet=Neon.U.wet.value>0,to=nx.k||o.k?5.9:11.5,a=clamp((to-q.v)*1.6,-3.4,1.7),a0=q.a;q.a=lerp(q.a,a,1-Math.exp(-8*dt));q.v=Math.max(0,q.v+q.a*dt);const ds=q.v*dt;q.s+=ds;L.at(q.s,o);
    q.g.position.set(o.x,0,o.z);q.g.rotation.y=Math.atan2(-o.hz,o.hx);
    // التوجيه يتبع انحناء المسار بنعومة، والدوران = المسافة ÷ نصف القطر
    L.at(q.s+1.6,nx);q.st=lerp(q.st||0,Math.atan(4.6*nx.k),1-Math.exp(-5*dt));q.ro-=ds/this.R;const lat=q.v*q.v*o.k;
    let fy=0,ry=0;for(let i=0;i<6;i++){const w=q.w[i],lx=this.AX[w.ax],lz=w.s*this.TW,x=o.x+o.hx*lx-o.hz*lz,z=o.z+o.hz*lx+o.hx*lz;
      // شعاع تعليق إلى أسفل: ارتفاع الأرض تحت العجلة محصور بشوط النابض، ونابض مخمّد
      const h=clamp(this.bump(x,z),0,this.STROKE);q.yv[i]+=((h-q.y[i])*420-q.yv[i]*30)*dt;q.y[i]=clamp(q.y[i]+q.yv[i]*dt,-.02,this.STROKE);w.pv.position.y=this.R+q.y[i];if(!w.ax)w.pv.rotation.y=-q.st;w.sp.rotation.z=q.ro;if(w.ax)ry+=q.y[i]/4;else fy+=q.y[i]/2}
    const sp=(k,v,t)=>{q[v]+=((t-q[k])*60-q[v]*9)*dt;q[k]+=q[v]*dt};sp('roll','rv',clamp(lat*.0105,-.07,.07));sp('pit','pv',clamp(q.a*.011,-.045,.03)+(fy-ry)*.16);q.ch.rotation.set(q.roll,0,q.pit);q.ch.position.y=(fy+ry)*.35;
    // ضوء الفرامل فوري، وضوء خلفي خافت ليلًا
    q.br=q.a<-.45&&to<q.v+.2?1:0;const nt=q.W.L.nt,e=q.br?3.2:lerp(.07,.5,nt);q.tail.color.setRGB(e,e*.05,e*.035);if(q.hl){const k=nt;q.hl.visible=k>.05;q.hl.material.uniforms.k.value=k;for(const b of q.bm)b.visible=k>.05}
    q.slip=Math.abs(lat)>5?(Math.abs(lat)-5)/2+Math.max(0,-q.a)*.12:0;q.wet=wet},
  fx(q,dt){
    const o=q.o,c=G.cam.position,d=Math.hypot(o.x-c.x,o.z-c.z);q.d=d;if(d>62||!S.set.q)return;q.ti-=dt;if(q.ti>0)return;q.ti=I.touch?.16:.08;const p=tmp2;
    for(const s of[-1,1]){const x=o.x-o.hx*2.9-o.hz*s,z=o.z-o.hz*2.9+o.hx*s;if(!q.wet&&q.slip>.02)FX.puff(p.set(x,.16,z),.25,1.1+q.slip,.4+q.slip*.3,0xb4aea6,false,.35);
      // الرذاذ يتمدد على امتداد المسار الأخير وتزداد كثافته مع السرعة
      if(q.wet&&q.v>3){FX.puff(p.set(x-o.hx*.4,.22,z-o.hz*.4),.18,.5+q.v*.09,.26+q.v*.022,0x93a7b2,false,.6);FX.part(p.set(x,.1,z),2,0x9fb8c4,.5+q.v*.06,.7)}}
  },
  // ثلاث درجات تفصيل بهامش 4 أمتار يمنع التقلب عند الحد
  lod(q){const D=[24,52],h=4;let l=q.lod<0?0:q.lod;if(l<2&&q.d>D[l]+h)l++;else if(l>0&&q.d<D[l-1]-h)l--;if(l!==q.lod){q.lod=l;q.L.forEach((g,i)=>g.visible=i===l)}},
  probe(q){if(!q.rt)return;const o=q.o;if(q.pn>=6){if(Math.hypot(o.x-(q.px||1e9),o.z-(q.pz||1e9))<22||q.d>40)return;q.px=o.x;q.pz=o.z;q.pn=0;q.cc.position.set(o.x,2.2,o.z);q.cc.updateMatrixWorld()}
    const r=G.r,i=q.pn++;q.g.visible=false;q.rt.texture.generateMipmaps=i===5;const tm=r.toneMapping,nu=r.shadowMap.needsUpdate;r.toneMapping=THREE.NoToneMapping;r.shadowMap.needsUpdate=false;const dp=q.W.dome.position.clone();q.W.dome.position.copy(q.cc.position);q.W.dome.updateMatrixWorld();r.setRenderTarget(q.rt,i);r.clear();r.render(G.scene,q.cc.children[i]);r.setRenderTarget(null);q.W.dome.position.copy(dp);r.toneMapping=tm;r.shadowMap.needsUpdate=nu;q.g.visible=true;
    if(i===5&&!q.em){q.em=true;const cl={};q.ch.traverse(m=>{if(m.isMesh&&m.material.userData.nk===3){const k=m.material.uuid;if(!cl[k]){const b=m.material,n=cl[k]=b.clone();n.onBeforeCompile=b.onBeforeCompile;const ck=b.customProgramCacheKey;n.customProgramCacheKey=()=>ck()+'pb';n.envMap=q.rt.texture;n.envMapIntensity=.9;n.userData=b.userData}m.material=cl[k]}});q.cl=Object.values(cl)}},
  // ——— القارب: أثران من الرغوة يتباعدان من مواضعه السابقة ———
  boat(W){
    const m=new Mesher(),h=0xe8e0cf,b=this.B={W,g:new THREE.Group(),n:44,p:[],t:0,a:0,v:6,c:W.X>50?[0,0,136,132]:[0,74,84,17]};
    for(let i=0;i<7;i++){const x=-3+i,w=i<5?1.05:i<6?.78:.36;m.cb(x,.35,0,1.06,.9,w*2,h,'paint').cb(x,.72,0,1.08,.12,w*2+.12,0x2f6670,'paint')}m.cb(-.6,1.5,0,1.9,1.3,1.5,h,'paint').cb(-.6,2.2,0,2.2,.1,1.8,0x2f6670,'paint').box(.36,1.35,-.62,.4,2,.62,'glass',0x1c2a30,0).limb([-1.3,2.2,0],[-1.3,3.7,0],.04,.03,0x8f9496,'steel',6).ball(-1.3,3.75,0,.09,.09,.09,0xfff0cf,'glow');b.g.add(m.build(false));W.group.add(b.g);
    const n=b.n,P=b.P=new Float32Array(n*4*3),K=b.K=new Float32Array(n*4*3),I=[];for(let s=0;s<2;s++)for(let i=0;i<n-1;i++){const a=(s*n+i)*2;I.push(a,a+2,a+1,a+1,a+2,a+3)}const g=b.geo=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(P,3));g.setAttribute('k',new THREE.BufferAttribute(K,3));g.setIndex(I);
    b.m=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,uniforms:{nz:Neon.U.nz,c:{value:new THREE.Color()}},vertexShader:'attribute vec3 k;varying vec3 v;varying vec2 p;void main(){v=k;p=position.xz;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}',fragmentShader:'uniform sampler2D nz;uniform vec3 c;varying vec3 v;varying vec2 p;void main(){float e=1.-v.x*v.x,f=texture2D(nz,p*.21).r*.6+texture2D(nz,p*.07).g*.6;gl_FragColor=vec4(c,smoothstep(.35,.75,f*e+v.y*.3)*e*v.y);}'}));b.m.frustumCulled=false;b.m.renderOrder=3;W.group.add(b.m);for(let i=0;i<n*3;i++)this.sail(b,.16)},
  sail(b,dt){
    const c=b.c,v=b.v=5.5+Math.sin(b.a*3)*2,rx=c[2],rz=c[3];b.a+=v*dt/Math.hypot(rx*Math.sin(b.a),rz*Math.cos(b.a));const x=c[0]+Math.cos(b.a)*rx,z=c[1]+Math.sin(b.a)*rz,l=Math.hypot(rx*Math.sin(b.a),rz*Math.cos(b.a)),hx=-Math.sin(b.a)*rx/l,hz=Math.cos(b.a)*rz/l,T=G.time;b.g.position.set(x,-1.55+Math.sin(T*1.1)*.06,z);b.g.rotation.set(Math.sin(T*.9)*.03,Math.atan2(-hz,hx),.03+Math.sin(T*1.3)*.02);
    b.t+=dt;if(!b.p.length||b.t>.3){b.t=0;let q=b.p.length<b.n?{}:b.p.pop();q.x=x-hx*2.6;q.z=z-hz*2.6;q.hx=hx;q.hz=hz;q.v=v;q.g=0;b.p.unshift(q)}for(const q of b.p)q.g+=dt;
    const N=b.p.length;for(let s=0;s<2;s++)for(let i=0;i<b.n;i++){const q=b.p[Math.min(i,N-1)],e=s?1:-1,g=q.g/(b.n*.3),sp=q.v/7,of=.5+q.g*.42*sp,w=(.28+q.g*.14)*sp,j=(s*b.n+i)*6,al=sp*Math.pow(Math.max(0,1-g),1.5)*.85;for(const u of[0,1]){const d=of+(u?w:-w),k=j+u*3;b.P[k]=q.x-q.hz*d*e;b.P[k+1]=-1.56;b.P[k+2]=q.z+q.hx*d*e;b.K[k]=u?1:-1;b.K[k+1]=al}}
    b.geo.attributes.position.needsUpdate=b.geo.attributes.k.needsUpdate=true;b.m.material.uniforms.c.value.copy(b.W.L.amb).lerp(b.W.L.sun,.35).multiplyScalar(lerp(.95,.16,b.W.L.nt))},
  world(W){this.T=this.B=null;if(!W.id.startsWith('harbor')&&W.X<50)return;if(W.lane)this.truck(W);this.boat(W)},
  step(dt){const q=this.T;if(q&&q.W===G.map){if(dt){const n=dt>.03?2:1;for(let i=0;i<n;i++)this.drive(q,dt/n)}this.fx(q,dt);this.lod(q);this.probe(q)}if(this.B&&dt)this.sail(this.B,dt)},
  dispose(){const q=this.T;if(q&&q.rt){q.rt.dispose();for(const m of q.cl||[])m.dispose()}this.T=this.B=null}
};
