'use strict';
// الطبيعة: تضاريس من ضجيج ثابت البذرة، شاطئ، عشب وأشجار مكررة على كرت الشاشة، وآثار إطارات
const Nature={
  // ضجيج قيم ببذرة ثابتة
  h2(i,j,s=0){const v=Math.sin(i*127.1+j*311.7+s*74.7)*43758.5453;return v-Math.floor(v)},
  n(x,z,s=0){const i=Math.floor(x),j=Math.floor(z),f=x-i,g=z-j,a=f*f*(3-2*f),b=g*g*(3-2*g);return lerp(lerp(this.h2(i,j,s),this.h2(i+1,j,s),a),lerp(this.h2(i,j+1,s),this.h2(i+1,j+1,s),a),b)},
  // ثلاثة مقاييس: تلال واسعة، ثم نتوءات، ثم خشونة
  n3(x,z){return this.n(x/58,z/58,1)*.62+this.n(x/21,z/21,2)*.27+this.n(x/7,z/7,3)*.11},
  mesh(P,I,mat,hex){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setIndex(I);g.computeVertexNormals();const n=P.length/3,U=new Float32Array(n*2),c=lin(hex),C=new Float32Array(n*3);for(let i=0;i<n;i++){U[i*2]=P[i*3]/8;U[i*2+1]=P[i*3+2]/8;C.set([c.r,c.g,c.b],i*3)}g.setAttribute('uv',new THREE.BufferAttribute(U,2));g.setAttribute('color',new THREE.BufferAttribute(C,3));const m=new THREE.Mesh(g,Mats.get(mat));m.receiveShadow=true;return m},
  // ——— تلال حول السوق والمحطة، بممر مستوٍ تحت الجسر والسكة ———
  hill(W,x,z){const st=W.id.startsWith('station'),r=Math.hypot(x,z),k=clamp((r-(st?62:74))/70,0,1);let h=(this.n3(x,z)-.3)*26*k*k*(3-2*k);if(st){const c=clamp((Math.abs(z+41)-7)/16,0,1);h*=c*c*(3-2*c)}return h},
  hills(W){
    const st=W.id.startsWith('station'),E=st?208:190,N=S.set.q?64:40,P=[],I=[],H=[];for(let j=0;j<=N;j++)for(let i=0;i<=N;i++){const x=(i/N*2-1)*E,z=(j/N*2-1)*E,y=this.hill(W,x,z);H.push(y);P.push(x,y-.04,z)}
    for(let j=0;j<N;j++)for(let i=0;i<N;i++){const a=j*(N+1)+i,b=a+1,c=a+N+1,d=c+1;if(st&&Math.max(H[a],H[b],H[c],H[d])<.02)continue;I.push(a,c,b,b,c,d)}
    W.group.add(W.hillM=this.mesh(P,I,'sand',st?0xc08a63:0xcdb186))},
  // ——— شاطئ الجزيرة: انحدار مموّج إلى ما تحت الماء ———
  beachY(W,x,z){const E=W.X+3,d=Math.max(Math.abs(x),Math.abs(z))-E;return d<0?0:-Math.pow(d/18,1.15)*3.6+(this.n(x/5,z/5,4)-.5)*.5*clamp(d/3,0,1)},
  beach(W){
    const E=W.X+3,N=S.set.q?176:96,D=[0,1.2,2.6,4.2,6,8.2,11,14.5,19],P=[],I=[];for(let j=0;j<D.length;j++)for(let i=0;i<=N;i++){const a=i/N*6.28318+.00001,c=Math.cos(a),s=Math.sin(a),k=1/Math.max(Math.abs(c),Math.abs(s)),d=D[j]*(.72+this.n(c*5+9,s*5+9,5)*.7),e=(E-.05+d)*k,x=c*e,z=s*e;P.push(x,j?this.beachY(W,x,z):.0,z)}
    for(let j=0;j<D.length-1;j++)for(let i=0;i<N;i++){const a=j*(N+1)+i,b=a+1,c=a+N+1,d=c+1;I.push(a,b,c,b,d,c)}W.group.add(this.mesh(P,I,'sand',0xcdb890));
    // صخور صغيرة تتبع ميل الأرض وقواعدها غائرة فيها
    const M=new Mesher(),q=new THREE.Quaternion(),q2=new THREE.Quaternion(),n=new THREE.Vector3(),up=V3(0,1,0);for(let i=0;i<150;i++){const a=this.h2(i,1)*6.283,c=Math.cos(a),s=Math.sin(a),k=1/Math.max(Math.abs(c),Math.abs(s)),e=(E+1+this.h2(i,2)*11)*k,x=c*e,z=s*e,r=.12+this.h2(i,3)**3*.9,y=this.beachY(W,x,z);n.set(this.beachY(W,x-.5,z)-this.beachY(W,x+.5,z),1,this.beachY(W,x,z-.5)-this.beachY(W,x,z+.5)).normalize();q.setFromUnitVectors(up,n).multiply(q2.setFromAxisAngle(up,i*2.4));M.geo(new THREE.DodecahedronGeometry(r,0),new THREE.Matrix4().compose(V3(x,y+r*.18,z),q,V3(1.2,.72,1)),'rock',[0x8d897c,0x7c7a70,0x9a9384][i%3])}
    W.group.add(M.build(false))},
  // ——— خامة النباتات المكررة ———
  // نقش أوراق العشب: القناع نفسه يقص الصورة والظل
  blades(){if(this.bt)return this.bt;const c=document.createElement('canvas');c.width=128;c.height=64;const x=c.getContext('2d');for(let i=0;i<44;i++){const X=4+this.h2(i,7)*120,h=26+this.h2(i,8)*36,b=(this.h2(i,9)-.5)*22,w=1.6+this.h2(i,10)*1.6,g=150+this.h2(i,11)*95|0;x.fillStyle=`rgb(${g*.95|0},${g},${g*.72|0})`;x.beginPath();x.moveTo(X-w,64);x.quadraticCurveTo(X-w*.6+b*.3,64-h*.6,X+b,64-h);x.quadraticCurveTo(X+w*.8+b*.3,64-h*.55,X+w,64);x.fill()}const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;t.anisotropy=Perf.af();return this.bt=t},
  WIND:'vec3 nw=(modelMatrix*instanceMatrix*vec4(0.,0.,0.,1.)).xyz;float ne=uv.y*uv.y;transformed.x+=(sin(tm*1.9+nw.x*.34+nw.z*.21)*.6+sin(tm*3.7+nw.x*.9)*.25)*ne*SW;transformed.z+=sin(tm*1.5+nw.z*.4)*ne*SW*.5;',
  // يضيف التموج وحد المسافة إلى مظلل الرأس، ثم التلاشي المنقّط في الأجزاء
  veg(m,sw,kind){
    const old=m.onBeforeCompile,U=Neon.U;m.onBeforeCompile=(s,r)=>{if(old)old.call(m,s,r);s.uniforms.tm=U.tm;let v=s.vertexShader;if(!/uniform float tm/.test(v))v='uniform float tm;\n'+v;if(!/attribute vec2 uv;|USE_UV/.test(v)&&!/#include <uv_pars_vertex>/.test(v))v=v;
      v='#define SW '+sw.toFixed(3)+'\nvarying float nDs;\n'+v.replace('#include <begin_vertex>',`#include <begin_vertex>\n${this.WIND}nDs=distance(nw,cameraPosition);${kind==='grass'?'transformed*=smoothstep(44.,30.,nDs);':''}`);s.vertexShader=v;if(kind==='grass')s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_begin>','#include <normal_fragment_begin>\nnormal=geometryNormal=normalize(vNormal);');
      if(kind!=='grass'&&kind!=='depth')s.fragmentShader='varying float nDs;\n'+s.fragmentShader.replace('#include <clipping_planes_fragment>',`{vec2 q=mod(floor(gl_FragCoord.xy),4.);float b=fract((q.x*.5+q.y*.25+mod(q.x+q.y,2.)*.5)+q.x*.0625+q.y*.1875),k=smoothstep(48.,58.,nDs);if(${kind==='near'?'k>b':'k<=b'})discard;}`)};
    const ck=m.customProgramCacheKey;m.customProgramCacheKey=()=>(ck?ck.call(m):'')+'v'+kind+sw;return m},
  // شبكات مكررة مقسّمة على مربعات الخريطة كي يستبعد مجال النظر ما خلفه
  blocks(W,L,size,geo,mat,o={}){
    const B={},O=new THREE.Object3D(),out=[];for(const t of L){const k=Math.floor(t[0]/size)+'_'+Math.floor(t[1]/size);(B[k]||(B[k]=[])).push(t)}
    for(const k in B){const l=B[k],[i,j]=k.split('_').map(Number),cx=(i+.5)*size,cz=(j+.5)*size,g=new THREE.BufferGeometry();for(const a in geo.attributes)g.setAttribute(a,geo.attributes[a]);if(geo.index)g.setIndex(geo.index);g.boundingSphere=new THREE.Sphere(V3(0,2,0),size*.75+(o.r||1));
      const q=new THREE.InstancedMesh(g,mat,l.length);l.forEach(([x,z,s,yaw,c,y=0],n)=>{O.position.set(x-cx,y,z-cz);O.rotation.set(0,yaw,0);O.scale.setScalar(s);O.updateMatrix();q.setMatrixAt(n,O.matrix);if(c)q.setColorAt(n,c)});q.position.set(cx,0,cz);q.receiveShadow=!o.flat;q.castShadow=!!o.cast;if(o.depth)q.customDepthMaterial=o.depth;q.userData.b=[cx,cz,o.far||1e9,size];W.group.add(q);out.push(q)}return out},
  grass(W){
    const big=W.X>50,cap=I.touch?S.set.q>1?3200:S.set.q?1800:0:[0,5200,9000][S.set.q];if(!big||!cap)return;const L=[],X=W.X-1.5,c=[0x7d8a4a,0x93935a,0x66773d].map(h=>lin(h).multiplyScalar(1.45));
    for(let i=0,n=0;n<cap&&i<cap*6;i++){const x=(this.h2(i,21)*2-1)*X,z=(this.h2(i,22)*2-1)*X,d=this.n(x/11,z/11,6)*.7+this.n(x/3.5,z/3.5,7)*.3;if(d<.47||this.h2(i,23)>(d-.42)*4)continue;if(Math.min(Math.abs(Math.abs(x)-30),Math.abs(Math.abs(z)-30))<3.1||!W.free(x,z)||W.floor(x,z,0,.5)>0)continue;n++;L.push([x,z,.75+this.h2(i,24)*.7,this.h2(i,25)*6.283,c[i%3]])}
    if(!this.gg){const P=[],U=[],N=[];for(let k=0;k<3;k++){const a=k*1.047,x=Math.cos(a)*.42,z=Math.sin(a)*.42;for(const[s,t]of[[-1,0],[1,0],[1,1],[-1,0],[1,1],[-1,1]]){P.push(x*s,t*.44-.02,z*s);U.push(s*.5+.5,t);N.push(0,1,0)}}const g=this.gg=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));
      const CUT=.42,map=this.blades();this.gm=this.veg(Neon.patch(new THREE.MeshStandardMaterial({map,alphaTest:CUT,side:THREE.DoubleSide,roughness:.9,metalness:0,envMapIntensity:.35}),7),.16,'grass');this.gd=this.veg(new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking,map,alphaTest:CUT,side:THREE.DoubleSide}),.16,'depth')}
    W.veg=(W.veg||[]).concat(this.blocks(W,L,23,this.gg,this.gm,{far:46,cast:S.set.q>1&&!I.touch,depth:this.gd}))},
  // ——— الصنوبر: شكل واحد مكرر، ولوحة مواجهة للكاميرا في البعيد ———
  trees(W){
    const T=W.trees;if(!T||!T.length)return;if(!this.tg){const M=new Mesher();World.prototype.pineG.call({m:M,r:(()=>{let s=77;return()=>(s=(s*16807)%2147483647)/2147483647})()},0,0,7);const b=M.b.leaf,g=this.tg=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(b.p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(b.n,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(b.u,2));g.setAttribute('color',new THREE.Float32BufferAttribute(b.c,3));
      const nm=Neon.patch(new THREE.MeshStandardMaterial({vertexColors:true,roughness:.85,metalness:0,envMapIntensity:.4}),7);this.tm=this.veg(nm,.1,'near');this.cm=this.veg(Neon.patch(new THREE.MeshStandardMaterial({vertexColors:true,roughness:.85,metalness:0,envMapIntensity:.4}),7),.1,'depth')}
    const c=[lin(0xffffff),lin(0xdfe8c8)],L=T.map((t,i)=>[t[0],t[1],t[2]/7,t[3],c[i%2]]);W.veg=(W.veg||[]).concat(this.blocks(W,L,46,this.tg,this.tm,{far:60,cast:true,r:4}));
    const bg=new THREE.PlaneGeometry(4.6,7.6).translate(0,3.7,0),bm=W.bbM=new THREE.MeshBasicMaterial({map:null,alphaTest:.45,side:THREE.DoubleSide});bm.onBeforeCompile=s=>{s.vertexShader='varying float nDs;\n'+s.vertexShader.replace('#include <project_vertex>','vec3 nw=(modelMatrix*instanceMatrix*vec4(0.,0.,0.,1.)).xyz,nf=cameraPosition-nw;nf.y=0.;nf=normalize(nf);float ns=length(instanceMatrix[0].xyz);nDs=distance(nw,cameraPosition);vec4 mvPosition=viewMatrix*vec4(nw+(vec3(nf.z,0.,-nf.x)*transformed.x+vec3(0.,transformed.y,0.))*ns,1.);gl_Position=projectionMatrix*mvPosition;');
      s.fragmentShader='varying float nDs;\n'+s.fragmentShader.replace('#include <clipping_planes_fragment>','{vec2 q=mod(floor(gl_FragCoord.xy),4.);float b=fract((q.x*.5+q.y*.25+mod(q.x+q.y,2.)*.5)+q.x*.0625+q.y*.1875),k=smoothstep(48.,58.,nDs);if(k<=b)discard;}')};
    const q=W.bb=new THREE.InstancedMesh(bg,bm,L.length),O=new THREE.Object3D();L.forEach(([x,z,s],i)=>{O.position.set(x,0,z);O.scale.setScalar(s);O.updateMatrix();q.setMatrixAt(i,O.matrix)});q.frustumCulled=false;W.group.add(q);this.shoot(W)},
  // تصوير الشجرة بضوء الساعة الحالية على لوحتها
  shoot(W){
    if(!W.bb)return;const r=G.r,t=W.bbT||(W.bbT=new THREE.WebGLRenderTarget(160,256,{type:THREE.HalfFloatType,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter})),s=new THREE.Scene(),q=new THREE.InstancedMesh(this.tg,this.cm,1),c=new THREE.OrthographicCamera(-2.3,2.3,3.8,-3.8,.1,40),L=W.L;q.setMatrixAt(0,new THREE.Matrix4());q.frustumCulled=false;const d=new THREE.DirectionalLight(L.sun,L.I);d.position.copy(L.dir);s.add(q,d,new THREE.HemisphereLight(L.amb,L.gnd,L.ambI));s.environment=G.scene.environment;c.position.set(0,3.7,20);
    const tm=r.toneMapping,cc=r.getClearColor(new THREE.Color()),ca=r.getClearAlpha();r.toneMapping=THREE.NoToneMapping;r.setRenderTarget(t);r.setClearColor(0x1c2616,0);r.clear();r.render(s,c);r.setRenderTarget(null);r.setClearColor(cc,ca);r.toneMapping=tm;if(W.bbM.map!==t.texture){W.bbM.map=t.texture;W.bbM.needsUpdate=true}},
  // المربعات البعيدة لا تدخل الرسم أصلًا
  step(W){if(!W.veg||Gfx.fr%10)return;const c=G.cam.position;for(const q of W.veg){const b=q.userData.b,d=Math.max(0,Math.hypot(b[0]-c.x,b[1]-c.z)-b[3]*.71);q.visible=d<b[2]}},
  // ——— آثار إطارات باهتة عند المنعطفات: 64 ملصقًا على الأكثر ———
  MAX:64,
  tires(W){
    const L=[],id=W.id;if(W.X>50)for(const x of[-30,30])for(const z of[-30,30])for(let q=0;q<2;q++){const a0=q*3.1416,cx=x+(q?-4.6:4.6),cz=z+(q?-4.6:4.6);for(let i=0;i<6;i++){const a=a0+3.1416+(i+.5)/6*1.57;L.push([cx+Math.cos(a)*4.6,cz+Math.sin(a)*4.6,-a+1.5708,.03])}}
    else if(id.startsWith('harbor')&&W.lane)for(const c of W.lane.corners)for(let i=0;i<8;i++){const a=c.a+(i+.5)/8*1.5708;L.push([c.x+Math.cos(a)*c.r,c.z+Math.sin(a)*c.r,-a+1.5708,.012])}
    if(!L.length)return;if(!this.tt){const c=document.createElement('canvas');c.width=64;c.height=64;const x=c.getContext('2d');for(const s of[13,51])for(let i=0;i<260;i++){const w=this.h2(i,s);x.fillStyle=`rgba(14,13,12,${.1+this.h2(i,s+1)*.2})`;x.fillRect(s-8+w*13,this.h2(i,s+2)*60,2.5,4)}this.tt=new THREE.CanvasTexture(c)}
    const n=Math.min(this.MAX,L.length),m=new THREE.InstancedMesh(new THREE.PlaneGeometry(1.95,1.45).rotateX(-Math.PI/2),new THREE.MeshStandardMaterial({map:this.tt,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,roughness:.8,opacity:.75}),n),O=new THREE.Object3D();for(let i=0;i<n;i++){const[x,z,a,y]=L[i];O.position.set(x,y,z);O.rotation.set(0,a,0);O.updateMatrix();m.setMatrixAt(i,O.matrix)}m.frustumCulled=false;m.renderOrder=1;m.receiveShadow=true;W.group.add(m);W.tireN=n},
  world(W){if(/souk|station/.test(W.id))this.hills(W);if(W.X>50){this.beach(W);this.grass(W);this.trees(W)}this.tires(W)}
};
