'use strict';
// وقت اليوم: ساعة واحدة (0 إلى 24) تحدد اتجاه الشمس ولونها وقوتها والسماء والضباب والمصابيح، ومعها خريطة الضوء المرتد المخبوزة
const Day={
  MAX:62,
  // ارتفاع الشمس بالدرجات: 8 درجات عند 17:30
  alt(h){return this.MAX*Math.sin((h-6)/12*Math.PI)},
  // شدة الضوء الرئيسي: تهبط إلى الصفر عند الأفق من الجهتين، فيتسلم القمر من الشمس بلا قفزة
  I(h){const a=this.alt(h);return a>0?2.9*(1-Math.exp(-a/4.2)):1.15*(1-Math.exp(a/7))},
  night(h){const k=clamp((2-this.alt(h))/7,0,1);return k*k*(3-2*k)},
  // محطات الألوان: قمة السماء، الأفق، أسفله، الشمس، الضوء المحيط، الأرض، الضباب، شدة المحيط
  K:[[0,0x070d1c,0x1b2c44,0x101a2a,0xa9bfe6,0x6a86b0,0x242a34,0x141f30,.8],[5,0x16233f,0x5a5068,0x3a3448,0xa9bfe6,0x7888a8,0x2c2a32,0x38394c,.75],[6.3,0x2c4a70,0xf0a878,0xd08460,0xffb070,0x9fb0c8,0x6a5248,0xc8987c,.55],
    [8,0x4c86a3,0xffdcb4,0xf3b893,0xffe2b8,0xc3d6e4,0x96705a,0xf0c9a6,.9],[13,0x3b86a8,0xf3e2bd,0xe6cfa0,0xfff0cf,0xc4dde6,0x9c8058,0xecd9b2,.95],[16,0x35789a,0xf6d6a4,0xe8bc8c,0xffe6b8,0xb8d4e0,0x94745a,0xecc79c,.85],
    [17.5,0x2b5a6b,0xf4a26b,0xe8794f,0xffc98a,0x9fc0cc,0x7a5a48,0xe0a07c,.62],[18.3,0x2a3358,0xe87850,0xb0484a,0xffa868,0x8f94bc,0x5c4040,0xa8645c,.6],[19.6,0x121b36,0x5c4660,0x30283c,0xa9bfe6,0x7888b0,0x30303a,0x30304a,.75],[21,0x070d1c,0x1b2c44,0x101a2a,0xa9bfe6,0x6a86b0,0x242a34,0x141f30,.8]],
  N:['top','hor','low','sun','amb','gnd','fog'],
  pal(h,o){const K=this.K,n=K.length;h=(h%24+24)%24;let i=n-1;while(K[i][0]>h)i--;const a=K[i],b=K[(i+1)%n],s=(b[0]-a[0]+24)%24,k=clamp((h-a[0])/s,0,1),e=k*k*(3-2*k);this.N.forEach((c,j)=>o[c].copy(lin(a[j+1])).lerp(this.c1.copy(lin(b[j+1])),e));o.ambI=lerp(a[8],b[8],e);return o},
  c1:new THREE.Color(),
  TOD:[0,6.6,12.6,17.5,22,0],
  // ——— تهيئة حالة الضوء لخريطة ———
  init(W,t){
    const free=!/[@N]/.test(W.id),m=free?S.set.tod||0:0;W.tod=S.set.tod||0;W.cyc=free&&m===5;W.hour=m&&m<5?this.TOD[m]:t.h;W.can=!!(t.night||W.cyc||this.night(W.hour)>.05);
    const L=W.L={dir:new THREE.Vector3()};for(const c of this.N)L[c]=new THREE.Color();
    // لون الخريطة وقوة شمسها مرساة عند ساعتها الأصلية
    W.cl=t.sunI/this.I(t.h);W.own=W.hour===t.h&&!W.cyc;if(m&&m<5)t.night=this.night(W.hour)>.5?1:0;if(t.night&&!t.neon)t.neon=THEMES.night.neon;this.light(W)},
  light(W){
    const t=W.theme,L=W.L,h=W.hour,a=this.alt(h),az=(t.az+(h-t.h)*15+(a>0?0:180))*Math.PI/180,e=Math.max(Math.abs(a),2)*Math.PI/180;
    if(W.own){for(const c of this.N)L[c].copy(lin(t[c]));L.ambI=t.ambI}else this.pal(h,L);
    L.dir.set(Math.cos(az)*Math.cos(e),Math.sin(e),Math.sin(az)*Math.cos(e));L.I=this.I(h)*(W.own?W.cl:1);L.nt=t.night&&W.own?1:this.night(h);t.sunI=L.I;return L},
  // ——— كل إطار: لا عمل إلا حين تتحرك الساعة ———
  step(t,dt){const W=G.map;if(!W||!W.L)return;if(W.cyc&&dt){W.hour=(W.hour+dt/30)%24;this.light(W);this.apply(W);this.env(W,dt);this.bakeStep(W)}this.bounce(W,dt)},
  apply(W){
    const L=W.L,t=W.theme,s=W.sun,U=W.dome.material.uniforms,N=Neon.U;s.color.copy(L.sun);s.intensity=L.I;(s.userData.dir||(s.userData.dir=new THREE.Vector3())).copy(L.dir);
    W.hemi.color.copy(L.amb);W.hemi.groundColor.copy(L.gnd);W.hemi.intensity=L.ambI;if(!W.cyc&&!Gfx.shOnce)s.position.copy(L.dir).multiplyScalar(90);
    U.a.value.copy(L.top);U.b.value.copy(L.hor);U.c.value.copy(L.low);U.s.value.copy(L.sun).multiplyScalar(Math.min(1,L.I/1.2));U.d.value.copy(L.dir);U.n.value=L.nt;U.e.value.copy(lin(0xff9a55)).multiplyScalar(L.nt);W.fog.color.copy(L.fog);
    if(W.sea){const q=W.sea.material.uniforms;q.h.value.copy(L.hor);q.f.value.copy(L.fog);q.fd.value=W.fog.density;q.s.value.copy(L.sun).multiplyScalar(Math.min(1,L.I/1.5));q.d.value.copy(L.dir);q.w.value.copy(lin(t.sea)).multiplyScalar(1-.7*(W.own?0:L.nt))}
    N.nt.value=L.nt;N.du.value.copy(L.gnd).multiplyScalar(lerp(1.1,.7,L.nt));N.sd.value.copy(L.dir);N.sc.value.copy(L.sun).multiplyScalar(L.I);
    const M=Mats.cache;if(M){M.glow.color.setScalar(lerp(1,2.4,L.nt));M.neon.color.setScalar(lerp(.75,1.9,L.nt))}
    G.vh.color.copy(L.amb);G.vh.groundColor.copy(L.gnd);G.vh.intensity=lerp(.5,.45,L.nt);G.vd.color.copy(L.sun);G.vd.intensity=lerp(Math.min(2.1,L.I*.9),1.1,L.nt);
    if(W.lit)for(const o of W.lit)o.value=L.nt},
  // انعكاس البيئة يُعاد حين تتغير السماء تغيرًا ملحوظًا فقط
  env(W,dt){const L=W.L,E=this.E||(this.E={t:0,d:new THREE.Vector3(),c:new THREE.Color(),h:new THREE.Color(),n:0});E.t+=dt||0;
    const df=(a,b)=>Math.abs(a.r-b.r)+Math.abs(a.g-b.g)+Math.abs(a.b-b.b);if(dt!==undefined&&E.W===W&&(E.t<2||L.dir.angleTo(E.d)<.07&&df(L.top,E.c)<.03&&df(L.hor,E.h)<.07))return;
    E.W=W;E.t=0;E.d.copy(L.dir);E.c.copy(L.top);E.h.copy(L.hor);E.n++;Gfx.env(W);Nature.shoot(W)},
  // ——— تكيّف التعريض: العين تتسع سريعًا عند دخول الظل، وتضيق أبطأ عند الخروج منه ———
  ex:1.2,
  base(L){const a=Math.asin(clamp(L.dir.y,0,1))*57.3;return lerp(1.12,1.5,L.nt)*(1+.38*(1-L.nt)*clamp((24-a)/16,0,1))},
  open(W,x,y,z){const g=W.gi;let o=1;if(g&&y<4){const i=clamp((x/W.gX*.5+.5)*g.w|0,0,g.w-1),j=clamp((z/W.gZ*.5+.5)*g.h|0,0,g.h-1);o=g.d[(j*g.w+i)*4+3]/255}return this.lit(W,x,y,z)?Math.max(o,.8):o},
  expose(W,dt){const c=G.cam.position,L=W.L;if(this.xW!==W){this.xW=W;this.xo=1;this.ex=this.base(L)}if(!dt)return;if(Gfx.fr%5===0)this.xo=G.state==='play'?this.open(W,c.x,c.y,c.z):1;const b=this.base(L),to=clamp(b*(1+(1-this.xo)*lerp(.42,.16,L.nt)),b*.9,b*1.45),k=to>this.ex?2.4:.9;this.ex+=(to-this.ex)*(1-Math.exp(-k*dt))},
  // ——— الإضاءة المرتدة: خريطة ضوء مخبوزة ———
  // كل خلية: لون الضوء المرتد عن الأرصفة والجدران المشمسة (أحمر أخضر أزرق)، ومقدار السماء المكشوفة (ألفا)
  pack(W){const o=W.occ,n=o.length,F=W.oc=new Float32Array(n*6);o.forEach((b,i)=>F.set([b.x0,b.x1,b.y0,b.y1,b.z0,b.z1],i*6));W.on=n},
  hit(W,ox,oy,oz,dx,dy,dz,max){
    const F=W.oc,ix=1/(dx||1e-9),iy=1/(dy||1e-9),iz=1/(dz||1e-9);let best=max,id=-1;
    for(let i=0,n=W.on*6;i<n;i+=6){let a=(F[i]-ox)*ix,b=(F[i+1]-ox)*ix;if(a>b){const q=a;a=b;b=q}if(b<0||a>=best)continue;let c=(F[i+4]-oz)*iz,d=(F[i+5]-oz)*iz;if(c>d){const q=c;c=d;d=q}if(c>a)a=c;if(d<b)b=d;if(a>b||b<0||a>=best)continue;c=(F[i+2]-oy)*iy;d=(F[i+3]-oy)*iy;if(c>d){const q=c;c=d;d=q}if(c>a)a=c;if(d<b)b=d;if(a<=b&&b>0&&a<best&&a>0){best=a;id=i}}
    if(dy<0){const t=-oy/dy;if(t>0&&t<best){best=t;id=-2}}this.t=best;return id},
  // هل النقطة في الشمس؟
  lit(W,x,y,z){const d=W.L.dir;return this.far(W,x,z)<y&&this.hit(W,x+d.x*.05,y+d.y*.05,z+d.z*.05,d.x,d.y,d.z,90)===-1},
  far(W,x,z){const g=W.shH;if(!g)return -1;const i=clamp((x/W.gX*.5+.5)*g.w|0,0,g.w-1),j=clamp((z/W.gZ*.5+.5)*g.h|0,0,g.h-1);return g.d[(j*g.w+i)*4]/255*32-1},
  DIR:(()=>{const a=[];for(let i=0;i<22;i++){const u=(i+.5)/22,y=1.35*u-.35,r=Math.sqrt(1-Math.min(1,y*y)),t=i*2.39996;a.push([Math.cos(t)*r,y,Math.sin(t)*r])}return a})(),
  bake(W){
    this.pack(W);const big=W.X>50,cs=big?4:1.5;W.gX=W.X+(big?0:6);W.gZ=W.Z+(big?0:W.id.startsWith('station')?24:6);const w=Math.ceil(W.gX*2/cs),h=Math.ceil(W.gZ*2/cs);
    const T=(n,l)=>{const t=new THREE.DataTexture(n,w,h,THREE.RGBAFormat);t.magFilter=t.minFilter=l;t.needsUpdate=true;return t};
    // ظل المباني الخارجية الثابتة: أعلى ارتفاع مظلل فوق كل خلية
    const H=new Uint8Array(w*h*4);W.shH={d:H,w,h};W.shT=T(H,THREE.LinearFilter);this.farBake(W);
    const d=new Uint8Array(w*h*4);W.gi={d,w,h,j:0};for(let j=0;j<h;j++)this.row(W,j);W.giT=T(d,THREE.LinearFilter);const U=Neon.U;U.gi.value=W.giT;U.sh.value=W.shT;U.gb.value.set(W.gX,W.gZ)},
  farBake(W){const g=W.shH,d=W.L.dir,k=d.y/Math.hypot(d.x,d.z),l=Math.hypot(d.x,d.z),ux=d.x/l,uz=d.z/l;W.shD=(W.shD||new THREE.Vector3()).copy(d);
    for(let j=0;j<g.h;j++)for(let i=0;i<g.w;i++){const x=((i+.5)/g.w*2-1)*W.gX,z=((j+.5)/g.h*2-1)*W.gZ;let H=-1;for(const b of W.farB){let a=(b.x0-x)/(ux||1e-9),c=(b.x1-x)/(ux||1e-9);if(a>c)[a,c]=[c,a];let e=(b.z0-z)/(uz||1e-9),f=(b.z1-z)/(uz||1e-9);if(e>f)[e,f]=[f,e];const s=Math.max(a,e,0);if(s<Math.min(c,f))H=Math.max(H,b.y1-s*k)}g.d[(j*g.w+i)*4]=clamp((H+1)/32*255,0,255)}if(W.shT)W.shT.needsUpdate=true},
  row(W,j){
    const g=W.gi,{w,h,d}=g,L=W.L,D=this.DIR,sun=L.dir,z=((j+.5)/h*2-1)*W.gZ,day=L.I*Math.min(1,sun.y*1.3+.25)*(1-L.nt*.8);
    for(let i=0;i<w;i++){const x=((i+.5)/w*2-1)*W.gX,y=1.1;let sky=0,sw=0,R=0,B=0;
      for(const q of D){const id=this.hit(W,x,y,z,q[0],q[1],q[2],26);const t=this.t;if(id===-1){if(q[1]>0){sky+=q[1];sw+=q[1]}continue}if(q[1]>0)sw+=q[1];
        const hx=x+q[0]*(t-.06),hy=y+q[1]*(t-.06),hz=z+q[2]*(t-.06);if(this.lit(W,hx,hy+.03,hz)){const f=1/(1+t*.12);R+=f;B+=f*.55}}
      const q=(j*w+i)*4,n=D.length;d[q]=clamp(R/n*day*2.1*L.sun.r*150,0,255);d[q+1]=clamp((R*.55+B*.35)/n*day*2.1*L.sun.g*150,0,255);d[q+2]=clamp(B/n*day*2.1*L.sun.b*110,0,255);d[q+3]=clamp((sw?sky/sw:1)*255,0,255)}},
  // في الدورة المتحركة يُعاد الخبز صفًا بعد صف
  bakeStep(W){const g=W.gi;if(!g||Gfx.fr%3)return;this.row(W,g.j);if(++g.j>=g.h){g.j=0;W.giT.needsUpdate=true;if(W.shD.angleTo(W.L.dir)>.03)this.farBake(W)}},
  // ——— وهج دافئ مرتد من الرمل المشمس قرب اللاعب ———
  bounce(W,dt){const m=G.me,b=this.b;if(!b)return;let to=0;if(m&&m.alive&&G.state==='play'&&!G.glide&&W.sand&&m.pos.y<.6){const f=fwd(G.look.yaw,0,tmp2);if(Gfx.fr%6===0){let n=0;for(const[a,c]of[[0,0],[.9,0],[0,.9],[1.6,0]])if(this.lit(W,m.pos.x+f.x*a-f.z*c,.06,m.pos.z+f.z*a+f.x*c))n++;this.bn=n/4}to=(this.bn||0)*(1-W.L.nt)*Math.min(1,W.L.I/2)}
    this.bk=lerp(this.bk||0,to,1-Math.exp(-4*dt));const on=this.bk>.01;G.vb.intensity=this.bk*.55;G.vb.color.copy(W.L.sun).multiply(this.c1.setRGB(1,.72,.45));if(W.bl){W.bl.intensity=this.bk*.7;W.bl.color.copy(G.vb.color);if(on)W.bl.position.set(m.pos.x-Math.sin(G.look.yaw)*.7,.28,m.pos.z-Math.cos(G.look.yaw)*.7)}},
  start(){G.vb=new THREE.DirectionalLight(0xffffff,0);G.vb.position.set(.2,-2,.6);G.vs.add(G.vb);this.b=1}
};
