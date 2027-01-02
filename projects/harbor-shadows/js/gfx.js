'use strict';
// محرك الرسوم: خامات فيزيائية، انعكاسات البيئة، ظلال تتبع اللاعب، تظليل تماس، توهج، ومعالجة لونية
const Gfx={
  ready:false,
  // ——— الخامات ———
  // يحوّل صورة إلى خريطة نتوءات باشتقاق السطوع
  normalFrom(cv,k=1.6){
    const n=cv.width,s=cv.getContext('2d').getImageData(0,0,n,n).data,h=new Float32Array(n*n);for(let i=0;i<n*n;i++)h[i]=(s[i*4]+s[i*4+1]+s[i*4+2])/765;
    const o=document.createElement('canvas');o.width=o.height=n;const x=o.getContext('2d'),d=x.createImageData(n,n),H=(a,b)=>h[((b+n)%n)*n+(a+n)%n];
    for(let j=0;j<n;j++)for(let i=0;i<n;i++){const X=(H(i-1,j)-H(i+1,j))*k,Y=(H(i,j+1)-H(i,j-1))*k,l=1/Math.hypot(X,Y,1),q=(j*n+i)*4;d.data[q]=(X*l*.5+.5)*255;d.data[q+1]=(-Y*l*.5+.5)*255;d.data[q+2]=(l*.5+.5)*255;d.data[q+3]=255}
    x.putImageData(d,0,0);return this.tex(o);
  },
  tex(img,srgb){const t=new THREE.CanvasTexture(img);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=Perf.af();if(srgb)t.encoding=THREE.sRGBEncoding;return t},
  // ضجيج متعدد الطبقات قابل للتكرار، للتربة والعشب والرمل
  ground(a,b,grit,sc=1){const n=512,c=document.createElement('canvas');c.width=c.height=n;const x=c.getContext('2d'),d=x.createImageData(n,n),L=[4,9,19,41,90,180].map(s=>({s,v:new Float32Array(s*s).map(()=>Math.random())}));
    for(let j=0;j<n;j++)for(let i=0;i<n;i++){let h=0,w=0,m=1;for(const{s,v}of L){const u=i/n*s,t=j/n*s,I=u|0,J=t|0,f=u-I,g=t-J,F=f*f*(3-2*f),Q=g*g*(3-2*g),A=(p,q)=>v[(q%s)*s+p%s];h+=m*lerp(lerp(A(I,J),A(I+1,J),F),lerp(A(I,J+1),A(I+1,J+1),F),Q);w+=m;m*=.72}h=clamp((h/w-.5)*2.1*sc+.5,0,1);const r=(Math.random()-.5)*grit,q=(j*n+i)*4;for(let k=0;k<3;k++)d.data[q+k]=lerp(a[k],b[k],h)+r;d.data[q+3]=255}
    x.putImageData(d,0,0);return c},
  img:{},
  loadImg(k,u){return new Promise(r=>{const i=new Image();i.onload=()=>{this.img[k]=i;r()};i.onerror=()=>r();i.src=u})},
  // خامة لكل نوع: خشونة ومعدنية وقوة النتوء
  P:{concrete:[.85,0,1],asphalt:[.62,0,1],metal:[.46,.35,1],crate:[.82,0,1],plaster:[.85,0,.8],wood:[.74,0,1],sand:[.92,0,1],grass:[.95,0,1],brick:[.85,0,1.2],plain:[.6,.12,0],leaf:[.8,0,0],rubber:[.95,0,0],rock:[.93,0,1.2],paint:[.38,0,.45],steel:[.32,1,.5],glass:[.04,.5,0],room:[.04,0,0]},
  // نوع السطح في وحدة النيون: 1 أرض، 2 جدار، 3 طلاء، 4 فولاذ، 6 صخر، 7 ورق، 8 مطاط
  K:{asphalt:1,sand:1,grass:1,concrete:2,plaster:2,brick:2,wood:2,crate:2,metal:3,paint:3,room:5,steel:4,rock:6,leaf:7,rubber:8},
  COAT:{paint:[1,.12],metal:[.4,.12]},
  TRI:{rock:5,sand:8,grass:8},
  // خريطة محزومة خطية واحدة: الأحمر انسداد، الأخضر خشونة، الأزرق معدنية، وألفا ارتفاع للتضاريس القريبة
  orm(k,src){
    const n=256,c=document.createElement('canvas');c.width=c.height=n;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(src,0,0,n,n);const s=x.getImageData(0,0,n,n).data,[R,M]=this.P[k],L=new Float32Array(n*n),d=new Uint8Array(n*n*4);for(let i=0;i<n*n;i++)L[i]=(s[i*4]+s[i*4+1]+s[i*4+2])/765;
    let B=L;for(let p=0;p<2;p++){const o=new Float32Array(n*n);for(let j=0;j<n;j++)for(let i=0;i<n;i++){let a=0;for(let q=-4;q<=4;q++)a+=p?B[((j+q+n)%n)*n+i]:B[j*n+(i+q+n)%n];o[j*n+i]=a/9}B=o}
    // بصمات باهتة وخدوش على الفولاذ العاري
    let F=null;if(k==='steel'){x.fillStyle='#000';x.fillRect(0,0,n,n);for(let i=0;i<46;i++){const X=Nature.h2(i,1,9)*n,Y=Nature.h2(i,2,9)*n,r=5+Nature.h2(i,3,9)*16,g=x.createRadialGradient(X,Y,0,X,Y,r);g.addColorStop(0,'rgba(255,255,255,.5)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(X-r,Y-r,r*2,r*2)}x.strokeStyle='rgba(255,255,255,.35)';x.lineWidth=.7;for(let i=0;i<70;i++){const X=Nature.h2(i,4,9)*n,Y=Nature.h2(i,5,9)*n;x.beginPath();x.moveTo(X,Y);x.lineTo(X+14+Nature.h2(i,6,9)*40,Y+Nature.h2(i,7,9)*3-1.5);x.stroke()}F=x.getImageData(0,0,n,n).data}
    const br=k==='brick';for(let j=0;j<n;j++)for(let i=0;i<n;i++){const a=j*n+i,q=((n-1-j)*n+i)*4,e=L[a]-B[a],h=br?clamp(1.25-(L[a]*.5+B[a]*.5-.55)*3.4,0,1):clamp(.6+e*2,0,1),f=F?F[a*4]/255:0;
      d[q]=255*(br?lerp(.62,1,h):clamp(1+Math.min(0,e)*2.2,.6,1));d[q+1]=255*clamp(F?R+f*.42:R-e*.5,.05,1);d[q+2]=255*M*(1-f*.25);d[q+3]=255*h}
    const t=new THREE.DataTexture(d,n,n,THREE.RGBAFormat);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.magFilter=THREE.LinearFilter;t.minFilter=THREE.LinearMipmapLinearFilter;t.generateMipmaps=true;t.anisotropy=Perf.af();t.needsUpdate=true;return t},
  material(k,cv){
    const p=this.P[k]||[.8,0,1],coat=this.COAT[k],m=new THREE[coat?'MeshPhysicalMaterial':'MeshStandardMaterial']({vertexColors:true,roughness:p[0],metalness:p[1],envMapIntensity:.55}),c=this.img[k+'_c'],n=this.img[k+'_n'];
    if(c){m.map=this.tex(c,true)}else if(cv)m.map=this.tex(cv,true);
    if(n)m.normalMap=this.tex(n);else if(c){const q=document.createElement('canvas');q.width=q.height=512;q.getContext('2d').drawImage(c,0,0,512,512);m.normalMap=this.normalFrom(q,2)}else if(cv)m.normalMap=this.normalFrom(cv,2.2); if(m.normalMap)m.normalScale.set(p[2],p[2]);if(coat){m.clearcoat=coat[0];m.clearcoatRoughness=coat[1]}
    if(['steel','brick','concrete','plaster','paint'].includes(k)&&(c||cv))m.userData.orm=this.orm(k,c||cv);if(k==='brick'&&G.r.capabilities.isWebGL2)m.userData.pom=1;if(k==='sand'||k==='grass')m.userData.soil=1;if(this.TRI[k]&&(!I.touch||S.set.q>1))m.userData.tri=this.TRI[k];if(k==='leaf')m.side=THREE.DoubleSide;if(this.K[k])Neon.patch(m,this.K[k]);return m;
  },
  // ——— البيئة المنعكسة ———
  env(W){
    const old=this.envT,g=this.pm||(this.pm=new THREE.PMREMGenerator(G.r)),s=new THREE.Scene(),d=W.dome.clone(),t=W.theme;s.add(d);
    const gr=new THREE.Mesh(new THREE.CircleGeometry(380,24).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({color:W.L.gnd.clone().multiplyScalar(lerp(.75,.25,W.L.nt))}));gr.position.y=-14;s.add(gr);
    // أشرطة ضوء ملوّنة على الجانبين ووهج دافئ في آخر الشارع، مع اللافتات والمصابيح في أماكنها
    if(W.L.nt>.5&&t.neon){const q=(x,y,z,w,h,c,k)=>{const o=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:lin(c).multiplyScalar(k),side:THREE.DoubleSide}));o.position.set(x,y,z);o.lookAt(0,2,0);s.add(o)},N=t.neon;for(const e of[-1,1])for(let i=-2;i<=2;i++){q(i*19,5+Math.abs(i)*1.5,e*33,13,.9,N[(i+4+(e>0?1:0))%N.length],7);q(i*17+4,10,e*38,1,8,N[(i+3+(e>0?2:0))%N.length],3)}q(62,4,0,46,9,0xff9a4a,2.6);
      for(const n of W.neons||[])if(n.on){const o=new THREE.Mesh(new THREE.PlaneGeometry(n.w,n.w/4),new THREE.MeshBasicMaterial({color:n.c.clone().multiplyScalar(5),side:THREE.DoubleSide}));o.position.set(...n.p);o.lookAt(n.p[0]+n.n[0],n.p[1],n.p[2]+n.n[1]);s.add(o)}
      for(const l of W.lamps||[])q(l[0],l[1],l[2],1.4,1.4,0xffc27a,9)}
    const tm=G.r.toneMapping;G.r.toneMapping=THREE.NoToneMapping;this.envT=g.fromScene(s,.012,1,500);s.traverse(o=>{if(o.geometry){o.geometry.dispose();o.material.dispose()}});G.r.toneMapping=tm;if(old)old.dispose();G.scene.environment=G.vs.environment=this.envT.texture;if(I.touch)this.probe()
  },
  // الهاتف: تُلخَّص البيئة مرة واحدة في تسعة معاملات كروية، فلا تقرأ كل نقطة خريطة السماء لحساب الضوء المحيط
  probe(){
    const r=G.r,N=16,rt=this.pbT||(this.pbT=new THREE.WebGLRenderTarget(N,N,{format:THREE.RGBAFormat,depthBuffer:false,generateMipmaps:false,minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter}));
    if(!this.pb){this.pb=[G.scene,G.vs].map(s=>{const l=new THREE.LightProbe();s.add(l);return l});const C=THREE.ShaderChunk;
      this.pbQ=new THREE.Mesh(new THREE.PlaneGeometry(2,2),new THREE.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,uniforms:{envMap:{value:null}},vertexShader:'void main(){gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:`#define ENVMAP_TYPE_CUBE_UV
        #define envMapTexelToLinear RGBEToLinear
        uniform sampler2D envMap;\n`+C.cube_uv_reflection_fragment+`
        void main(){vec2 c=floor(gl_FragCoord.xy);float i=c.y*${N}.+c.x,y=1.-(i+.5)/${N*N/2}.,a=i*2.399963,s=sqrt(1.-y*y);gl_FragColor=LinearToRGBE(vec4(textureCubeUV(envMap,vec3(cos(a)*s,y,sin(a)*s),.5).rgb,1.));}`}));this.pbQ.frustumCulled=false;this.pbS=new THREE.Scene();this.pbS.add(this.pbQ);this.pbC=new THREE.Camera()}
    this.pbQ.material.uniforms.envMap.value=this.envT.texture;const o=r.getRenderTarget();r.setRenderTarget(rt);r.render(this.pbS,this.pbC);const d=new Uint8Array(N*N*4);r.readRenderTargetPixels(rt,0,0,N,N,d);r.setRenderTarget(o);
    const c=this.pb[0].sh.coefficients,n=new THREE.Vector3(),B=new Array(9);for(const v of c)v.set(0,0,0);
    for(let i=0;i<N*N;i++){const y=1-(i+.5)/(N*N/2),a=i*2.399963,s=Math.sqrt(1-y*y),e=2**(d[i*4+3]-128)/255*4*Math.PI/(N*N);n.set(Math.cos(a)*s,y,Math.sin(a)*s);THREE.SphericalHarmonics3.getBasisAt(n,B);for(let k=0;k<9;k++){c[k].x+=d[i*4]*e*B[k];c[k].y+=d[i*4+1]*e*B[k];c[k].z+=d[i*4+2]*e*B[k]}}
    this.pb[1].sh.copy(this.pb[0].sh)},
  EXK:.8,
  // ——— الظلال ———
  // الخرائط الصغيرة: إطار ثابت محكم حول الساحة كلها. الجزيرة: إطار يتبع اللاعب ويقفز خلية كاملة
  BIAS:[-.00022,1.35],
  shadow(){
    const W=G.map,s=W.sun,on=S.set.sh>0&&W.L.I>.02;if(s.castShadow!==on)s.castShadow=on;if(!on)Neon.U.sa.value.set(0,0);if(!on||S.set.q===0&&this.shQ===W&&!W.cyc)return;
    if(this.shQ===W&&Perf.half()&&G.state==='play'&&this.fr&1&&G.cam.position.distanceToSquared(this.shP)<4)return;(this.shP||(this.shP=new THREE.Vector3())).copy(G.cam.position);
    const c=s.shadow.camera,d=s.userData.dir,big=W.X>50,still=S.set.q===0,sz=S.set.sh<2&&!still?1024:2048;
    const rx=this.sx||(this.sx=new THREE.Vector3()),ry=this.sy||(this.sy=new THREE.Vector3()),p=tmp;rx.set(0,1,0).cross(d).normalize();ry.copy(d).cross(rx);let l,r,b,t,n,f;
    if(big&&!still){const R=G.glide&&G.me.pos.y>14?100:58,v=fwd(G.state==='lobby'?G.cam.rotation.y:G.look.yaw,0,tmp2),st=R*2/sz;p.set(G.cam.position.x+v.x*R*.55,0,G.cam.position.z+v.z*R*.55);
      const a=Math.round(p.dot(rx)/st)*st,e=Math.round(p.dot(ry)/st)*st,g=p.dot(d);p.set(0,0,0).addScaledVector(rx,a).addScaledVector(ry,e).addScaledVector(d,g);l=b=-R;r=t=R;n=1;f=R*2+150}
    else{p.set(0,0,0);l=b=1e9;r=t=-1e9;let z0=1e9;for(const x of[-W.X-1,W.X+1])for(const y of[0,9])for(const z of[-W.Z-1,W.Z+1]){const X=x*rx.x+y*rx.y+z*rx.z,Y=x*ry.x+y*ry.y+z*ry.z,Z=x*d.x+y*d.y+z*d.z;l=Math.min(l,X);r=Math.max(r,X);b=Math.min(b,Y);t=Math.max(t,Y);z0=Math.min(z0,Z)}const R=Math.hypot(W.X,W.Z)+4;n=1;f=R+71-z0}
    Neon.U.sa.value.set(big&&!still?0:W.X,W.Z);const D=Math.hypot(W.X,W.Z)+4,far=(big&&!still)?0:D+70,fit=[l,r,b,t].map(v=>v.toFixed(2)).join()+sz;
    if(this.shR!==fit||this.shQ!==W){if(this.shQ!==W||this.shZ!==sz){s.shadow.mapSize.set(sz,sz);if(s.shadow.map){s.shadow.map.dispose();s.shadow.map=null}this.shZ=sz}this.shR=fit;this.shQ=W;c.left=l;c.right=r;c.bottom=b;c.top=t;c.near=n;c.far=f;c.updateProjectionMatrix();const tx=Math.max(r-l,t-b)/sz;s.shadow.bias=this.BIAS[0];s.shadow.normalBias=tx*this.BIAS[1]}
    s.target.position.copy(p);s.position.copy(p).addScaledVector(d,far||(r+70));s.target.updateMatrixWorld();G.r.shadowMap.needsUpdate=true;
  },
  // ——— المعالجة بعد الرسم ———
  post:null,
  setup(){
    const q=S.set.q,r=G.r;if(this.post){for(const k in this.post.t)this.post.t[k].dispose();this.post=null}
    const on=q>0&&r.capabilities.isWebGL2&&(r.extensions.get('EXT_color_buffer_float')||r.extensions.get('EXT_color_buffer_half_float'));const tm=on?THREE.NoToneMapping:THREE.ACESFilmicToneMapping;
    if(r.toneMapping!==tm){r.toneMapping=tm;const f=o=>{for(const m of[].concat(o.material||[]))m.needsUpdate=true};G.scene.traverse(f);G.vs.traverse(f)}
    if(!on)return;const bs=I.touch&&q<2?2:1,w=Math.max(2,Math.floor(G.w*G.pr)),h=Math.max(2,Math.floor(G.h*G.pr)),L={minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,format:THREE.RGBAFormat,depthBuffer:false,stencilBuffer:false},HF=Object.assign({},L,{type:THREE.HalfFloatType});
    const t={main:new THREE.WebGLRenderTarget(w,h,Object.assign({},HF,{depthBuffer:true})),b1:new THREE.WebGLRenderTarget(w>>bs,h>>bs,HF),b2:new THREE.WebGLRenderTarget(w>>bs,h>>bs,HF),b3:new THREE.WebGLRenderTarget(w>>4,h>>4,HF),b4:new THREE.WebGLRenderTarget(w>>4,h>>4,HF),out:new THREE.WebGLRenderTarget(w,h,L)};
    t.main.depthTexture=new THREE.DepthTexture(w,h,THREE.UnsignedIntType);if(S.set.mb&&!(S.set.dyn&&Perf.lv>=2&&Perf.scale()<1))t.mb=new THREE.WebGLRenderTarget(w,h,Object.assign({},HF,{depthBuffer:true}));{const k=q>1?.5:.36;t.rf=new THREE.WebGLRenderTarget(Math.max(2,w*k|0),Math.max(2,h*k|0),Object.assign({},HF,{depthBuffer:true,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter}))}this.pv=null;
    if(q>1)t.ao=new THREE.WebGLRenderTarget(w>>1,h>>1,L);if(q>1&&!I.touch)t.gs=new THREE.WebGLRenderTarget(w>>2,h>>2,L);if(G.map&&G.map.sea&&(!I.touch||q>1)){t.sd=new THREE.WebGLRenderTarget(w>>1,h>>1,Object.assign({},L,{depthBuffer:true,minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter}));t.sd.depthTexture=new THREE.DepthTexture(w>>1,h>>1,THREE.UnsignedIntType)}this.post={t,w,h};
    if(!this.quad){this.qs=new THREE.Scene();this.qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1);this.quad=new THREE.Mesh(new THREE.PlaneGeometry(2,2));this.quad.frustumCulled=false;this.qs.add(this.quad);
      const M=(fs,u,o)=>new THREE.ShaderMaterial(Object.assign({depthTest:false,depthWrite:false,toneMapped:false,uniforms:Object.fromEntries(Object.entries(u).map(([k,v])=>[k,{value:v}])),vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 u;'+fs},o));
      this.m={
        ao:M(`uniform sampler2D d;uniform vec2 px,cn;uniform vec2 pj;float z(vec2 p){float v=texture2D(d,p).x*2.-1.;return 2.*cn.x*cn.y/(cn.y+cn.x-v*(cn.y-cn.x));}
          vec3 P(vec2 p){float e=z(p);return vec3((p*2.-1.)*pj*e,e);}
          void main(){vec3 c=P(u);if(c.z>70.){gl_FragColor=vec4(1.);return;}vec3 a=P(u+vec2(px.x,0.))-c,a2=c-P(u-vec2(px.x,0.)),b=P(u+vec2(0.,px.y))-c,b2=c-P(u-vec2(0.,px.y));vec3 n=normalize(cross(abs(a.z)<abs(a2.z)?a:a2,abs(b.z)<abs(b2.z)?b:b2));if(n.z>0.)n=-n;
          float r=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5)*6.283,o=0.;float R=.75/(pj.y*c.z);for(int i=0;i<12;i++){float f=(float(i)+.5)/12.;float t=r+float(i)*2.4;vec2 q=u+vec2(cos(t)*pj.y/pj.x,sin(t))*R*f*.5;vec3 v=P(q)-c;float l=length(v)+1e-4;o+=max(0.,dot(v/l,n)-.12)*smoothstep(1.1,.25,l);}
          gl_FragColor=vec4(vec3(mix(clamp(1.-o/12.*2.6,0.,1.),1.,smoothstep(40.,70.,c.z))),1.);}`,{d:null,px:new THREE.Vector2(),cn:new THREE.Vector2(),pj:new THREE.Vector2()}),
        // أعمدة ضوء بربع الدقة: تجميع السماء المكشوفة نحو قرص الشمس، والعمق يحجب
        gs:M(`uniform sampler2D a,d;uniform vec2 sp,cn;uniform float asp;void main(){vec2 s=(sp-u)/20.;float j=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5),o=0.,w=1.,W=0.;vec2 p=u+s*j;for(int i=0;i<20;i++){float v=texture2D(d,p).x*2.-1.,z=2.*cn.x*cn.y/(cn.y+cn.x-v*(cn.y-cn.x));vec2 e=(p-sp)*vec2(asp,1.);o+=step(250.,z)*step(0.,p.x)*step(p.x,1.)*step(0.,p.y)*step(p.y,1.)*exp(-dot(e,e)*7.)*w;W+=w;w*=.95;p+=s;}gl_FragColor=vec4(vec3(o/W),1.);}`,{a:null,d:null,sp:new THREE.Vector2(),cn:new THREE.Vector2(),asp:1}),
        // عمق الميدان في المعاينة: البؤرة على الوجه أو السلاح
        df:M(`uniform sampler2D a,d;uniform vec2 px,cn;uniform float f;float z(vec2 p){float v=texture2D(d,p).x*2.-1.;return 2.*cn.x*cn.y/(cn.y+cn.x-v*(cn.y-cn.x));}float C(float e){return clamp((e-f*1.18)/e*1.25,0.,1.);}
          void main(){float c=C(z(u));vec3 s=texture2D(a,u).rgb;if(c>.03){float w=1.,j=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5)*6.283;s=min(s,vec3(8.));for(int i=0;i<26;i++){float r=sqrt((float(i)+.5)/26.),t=j+float(i)*2.4;vec2 q=u+vec2(cos(t),sin(t))*r*c*11.*px;float k=C(z(q));k=step(.03,k);s+=min(texture2D(a,q).rgb,vec3(8.))*k;w+=k;}s/=w;}gl_FragColor=vec4(s,1.);}`,{a:null,d:null,px:new THREE.Vector2(),cn:new THREE.Vector2(),f:3}),
        mul:M(`uniform sampler2D a;uniform vec2 px;void main(){float s=0.;for(int i=0;i<4;i++)for(int j=0;j<4;j++)s+=texture2D(a,u+(vec2(float(i),float(j))-1.5)*px).r;gl_FragColor=vec4(vec3(s/16.),1.);}`,{a:null,px:new THREE.Vector2()},{blending:THREE.CustomBlending,blendSrc:THREE.ZeroFactor,blendDst:THREE.SrcColorFactor,transparent:true}),
        // ضبابية الحركة من العمق وموضع الكاميرا السابق؛ المقاتلون والآلات خارجها (قناة ألفا أقل من 0.7)
        mb:M(`uniform sampler2D a,d;uniform mat4 m;uniform float k;uniform vec2 px;void main(){vec4 c=texture2D(a,u);gl_FragColor=c;if(c.a<.7)return;vec4 q=m*vec4(vec3(u,texture2D(d,u).x)*2.-1.,1.);vec2 v=(u-(q.xy/q.w*.5+.5))*k;float l=length(v);if(l<px.x*.8)return;v*=min(1.,.03/l);
          float j=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5)-.5,w=1.;vec3 s=c.rgb;for(int i=0;i<8;i++){vec4 e=texture2D(a,u+v*((float(i)+.5+j)/8.-.5));if(e.a>.7){s+=min(e.rgb,vec3(6.));w+=1.;}}gl_FragColor=vec4(s/w,1.);}`,{a:null,d:null,m:new THREE.Matrix4(),k:1,px:new THREE.Vector2()}),
        br:M(`uniform sampler2D a;uniform vec2 px;uniform float th;void main(){vec3 c=vec3(0.);for(int i=0;i<2;i++)for(int j=0;j<2;j++)c+=min(texture2D(a,u+(vec2(float(i),float(j))*2.-1.)*px).rgb,vec3(12.));c*=.25;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(th,th*2.2,l),1.);}`,{a:null,px:new THREE.Vector2(),th:1}),
        bl:M(`uniform sampler2D a;uniform vec2 dr;void main(){vec3 c=texture2D(a,u).rgb*.204;c+=(texture2D(a,u+dr*1.41).rgb+texture2D(a,u-dr*1.41).rgb)*.304;c+=(texture2D(a,u+dr*3.29).rgb+texture2D(a,u-dr*3.29).rgb)*.094;gl_FragColor=vec4(c,1.);}`,{a:null,dr:new THREE.Vector2()}),
        fin:M(`uniform sampler2D a,b,c,g;uniform vec3 gc;uniform float t,ex,hurt,sup;uniform vec2 px;vec3 aces(vec3 x){x*=.62;return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
          void main(){vec3 k=texture2D(a,u).rgb;k+=texture2D(b,u).rgb*.42+texture2D(c,u).rgb*.36;if(gc.r+gc.g>0.){float q=(texture2D(g,u+px*vec2(2.5,1.)).r+texture2D(g,u+px*vec2(-1.,2.5)).r+texture2D(g,u-px*vec2(2.5,1.)).r+texture2D(g,u-px*vec2(-1.,2.5)).r)*.25;k+=gc*q;}k*=ex;k=aces(k);float l=dot(k,vec3(.2126,.7152,.0722));
          k=mix(vec3(l),k,.76);k=mix(k,k*vec3(.90,1.0,1.07),(1.-smoothstep(0.,.45,l))*.75);k=mix(k,k*vec3(1.05,1.0,.93),smoothstep(.35,.75,l)*(1.-smoothstep(.8,1.,l)*.75)*.7);k=pow(k,vec3(1./2.2));k=mix(k,k*k*(3.-2.*k),.32);
          vec2 v=u-.5;k*=1.-dot(v,v)*(.24+sup*1.9);k=mix(k,vec3(dot(k,vec3(.33))),sup*smoothstep(.02,.3,dot(v,v))*.7);k+=(fract(sin(dot(u*vec2(917.,613.)+t,vec2(12.9898,78.233)))*43758.5)-.5)*.0098;k=mix(k,vec3(dot(k,vec3(.33))),hurt*.8);gl_FragColor=vec4(k,dot(k,vec3(.299,.587,.114)));}`,{a:null,b:null,c:null,g:null,gc:new THREE.Vector3(),t:0,ex:1,hurt:0,sup:0,px:new THREE.Vector2()}),
        fx:M(`uniform sampler2D a;uniform vec2 px;void main(){vec4 m=texture2D(a,u),N=texture2D(a,u+vec2(0.,px.y)),Q=texture2D(a,u-vec2(0.,px.y)),E=texture2D(a,u+vec2(px.x,0.)),W=texture2D(a,u-vec2(px.x,0.));float n=N.a,s=Q.a,e=E.a,w=W.a;float lo=min(m.a,min(min(n,s),min(e,w))),hi=max(m.a,max(max(n,s),max(e,w)));
          if(hi-lo<max(.04,hi*.1)){vec3 sh=m.rgb*1.6-.15*(E.rgb+W.rgb+N.rgb+Q.rgb);gl_FragColor=vec4(sh,1.);return;}
          float a1=texture2D(a,u+vec2(-px.x,px.y)).a,a2=texture2D(a,u+px).a,a3=texture2D(a,u-px).a,a4=texture2D(a,u+vec2(px.x,-px.y)).a;vec2 d=vec2(-((a1+a2)-(a3+a4)),((a1+a3)-(a2+a4)));float r=max((a1+a2+a3+a4)*.03125,.0078);d=clamp(d/(min(abs(d.x),abs(d.y))+r),-8.,8.)*px;
          vec3 A=.5*(texture2D(a,u+d*(1./3.-.5)).rgb+texture2D(a,u+d*(2./3.-.5)).rgb),B=A*.5+.25*(texture2D(a,u-d*.5).rgb+texture2D(a,u+d*.5).rgb);float b=dot(B,vec3(.299,.587,.114));gl_FragColor=vec4(b<lo||b>hi?A:B,1.);}`,{a:null,px:new THREE.Vector2()})}}
  },
  pass(m,rt,u){for(const k in u){const v=m.uniforms[k];if(v.value&&v.value.isVector2)v.value.set(u[k][0],u[k][1]);else if(v.value&&v.value.isMatrix4)v.value.copy(u[k]);else v.value=u[k]}this.quad.material=m;G.r.setRenderTarget(rt);G.r.render(this.qs,this.qc)},
  // الطلاء اللامع طبقة إضافية: يُترك للجودة العالية على الهاتف
  coats(){const on=!I.touch||S.set.q>1;for(const m of Neon.mats)if(m.isMeshPhysicalMaterial){if(m.userData.cc===undefined)m.userData.cc=m.clearcoat;const v=on?m.userData.cc:0;if(m.clearcoat!==v){m.clearcoat=v;m.needsUpdate=true}}},
  // عمق المباني يُرسم أولًا بلا لون، فلا تُلوَّن الأسطح المحجوبة
  depth(c){
    const W=G.map;if(this.preW!==W){this.preW=W;const s=this.pre=new THREE.Scene();s.autoUpdate=false;const D=this.preM||(this.preM=[THREE.FrontSide,THREE.BackSide,THREE.DoubleSide].map(side=>new THREE.MeshBasicMaterial({colorWrite:false,side,polygonOffset:true,polygonOffsetFactor:1,polygonOffsetUnits:1})));
      for(const q of W.group.children){const m=q.material;if(!q.isMesh||q.isSkinnedMesh||q.isInstancedMesh||!m||!m.isMeshStandardMaterial||m.transparent||m.alphaTest||!(q.layers.mask&1))continue;const g=q.geometry;if((g.index?g.index.count:g.attributes.position.count)<900)continue;const o=new THREE.Mesh(g,D[m.side]);o.matrixAutoUpdate=false;o.matrixWorld=q.matrixWorld;o.userData.q=q;s.add(o)}}
    for(const o of this.pre.children)o.visible=o.userData.q.visible;G.r.render(this.pre,c)},
  // ترجمة كل المظلّلات قبل بدء اللعب كي لا يتقطّع أول انفجار أو قنبلة
  warm(){if(G.fill)G.fill.visible=false;const r=G.r,g=new THREE.PlaneGeometry(.1,.1);if(!this.wm){this.wm=new THREE.Group();this.wm.visible=false;this.wm.add(new THREE.Mesh(g,G.nadeM()),new THREE.Mesh(g,Mach.ringM()));G.scene.add(this.wm)}
    r.setRenderTarget(this.post?this.post.t.main:null);r.compile(G.scene,G.cam);r.compile(G.vs,G.vc);if(this.post){this.quad.material=this.m.mb;r.compile(this.qs,this.qc)}r.setRenderTarget(null)},
  fr:0,
  render(){
    this.fr++;G.scene.updateMatrixWorld();Nature.step(G.map);const se=G.map.sea;if(se){se.visible=Neon.seaOn=Neon.seaSeen(G.cam)}
    const r=G.r,p=this.post;this.shadow();if(!p){r.toneMappingExposure=Day.ex*this.EXK;if(se)se.material.uniforms.hd.value=0;r.setRenderTarget(null);r.clear();this.depth(G.cam);r.render(G.scene,G.cam);r.clearDepth();if(G.hold.visible)r.render(G.vs,G.vc);return}
    const t=p.t,m=this.m,w=p.w,h=p.h,c=G.cam;let src=t.main;Neon.reflect();if(se){const q=se.material.uniforms,on=!!t.sd&&se.visible;q.hd.value=on?1:0;if(on){r.setRenderTarget(t.sd);r.clear();this.depth(c);q.sd.value=t.sd.depthTexture;q.px.value.set(1/w,1/h);q.cn.value.set(c.near,c.far)}}r.setRenderTarget(t.main);r.clear();this.depth(c);r.render(G.scene,c);
    if(t.ao){const y=Math.tan(c.fov*Math.PI/360);this.pass(m.ao,t.ao,{d:t.main.depthTexture,px:[1/w,1/h],cn:[c.near,c.far],pj:[y*c.aspect,y]});this.pass(m.mul,t.main,{a:t.ao.texture,px:[2/w,2/h]})}
    const vp=(this.vp||(this.vp=new THREE.Matrix4())).multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse);
    if(t.mb&&Perf.blur()&&this.pv&&G.dt>0&&G.state==='play'&&!G.paused&&c.position.distanceToSquared(this.pc)<4&&vp.elements.some((v,i)=>Math.abs(v-this.pv.elements[i])>4e-4)){const M=(this.mm||(this.mm=new THREE.Matrix4())).copy(vp).invert().premultiply(this.pv),ads=G.me&&G.me.adsP||0;
      this.pass(m.mb,t.mb,{a:t.main.texture,d:t.main.depthTexture,m:M,k:.011/clamp(G.dt,.004,.05)*(1-ads*.65),px:[1/w,1/h]});src=t.mb}
    if(t.mb){(this.pv||(this.pv=new THREE.Matrix4())).copy(vp);(this.pc||(this.pc=new THREE.Vector3())).copy(c.position)}
    if(S.set.q>1&&G.state==='lobby'){if(!t.df)t.df=new THREE.WebGLRenderTarget(w,h,{type:THREE.HalfFloatType,format:THREE.RGBAFormat,minFilter:THREE.LinearFilter,stencilBuffer:false});this.pass(m.df,t.df,{a:src.texture,d:t.main.depthTexture,px:[1/w*w/844,1/h*w/844],cn:[c.near,c.far],f:UI.tab==='gun'?1.1:3.6});src=t.df}else if(t.df){t.df.dispose();delete t.df}
    // أعمدة الضوء تبهت حين تصير الشمس خلف الكاميرا
    const L=G.map.L,gc=m.fin.uniforms.gc.value;gc.set(0,0,0);if(t.gs){const q=fwd(c.rotation.y,c.rotation.x,this.g1||(this.g1=new THREE.Vector3())),k=clamp((q.dot(L.dir)-.25)/.5,0,1)*(1-L.nt)*Math.min(1,L.I)*(G.map.theme.rain?0:1);if(k>.01){const s=(this.g2||(this.g2=new THREE.Vector3())).copy(c.position).addScaledVector(L.dir,100).project(c);this.pass(m.gs,t.gs,{d:t.main.depthTexture,sp:[s.x*.5+.5,s.y*.5+.5],cn:[c.near,c.far],asp:c.aspect});gc.set(L.sun.r,L.sun.g,L.sun.b).multiplyScalar(k*.26)}}
    r.setRenderTarget(src);r.clearDepth();if(G.hold.visible)r.render(G.vs,G.vc);
    this.pass(m.br,t.b1,{a:src.texture,px:[1/w,1/h],th:lerp(1.15,.95,G.map.L.nt)});this.pass(m.bl,t.b2,{a:t.b1.texture,dr:[3.4/w,0]});this.pass(m.bl,t.b1,{a:t.b2.texture,dr:[0,3.4/h]});
    this.pass(m.bl,t.b3,{a:t.b1.texture,dr:[16/w,0]});this.pass(m.bl,t.b4,{a:t.b3.texture,dr:[0,16/h]});
    this.pass(m.fin,t.out,{a:src.texture,b:t.b1.texture,c:t.b4.texture,t:(G.time%7)*.37,g:t.gs?t.gs.texture:null,ex:Day.ex,hurt:G.state==='play'&&!G.me.alive?1:0,sup:G.state==='play'?Feel.sup:0});this.pass(m.fx,null,{a:t.out.texture,px:[1/w,1/h]});
  }
};
// ——— الجنود الواقعيون (شبكة وهيكل وحركات من assets/soldier.js) ———
const Sol={
  gltf:null,arms:{},cache:{},
  async load(){
await new Promise((ok,no)=>{const t=document.createElement('script');t.src='assets/soldier.js';t.onload=ok;t.onerror=no;document.head.append(t)});const buf=Uint8Array.from(atob(window.SOLDIER),c=>c.charCodeAt(0)).buffer;window.SOLDIER=null;
    const g=await new Promise((ok,no)=>new THREE.GLTFLoader().parse(buf,'',ok,no)); this.clips=Object.fromEntries(g.animations.map(a=>[a.name,a]));
    for(const n of['rifleLeft','rifleRight','pistolLeft','pistolRight']){const o=g.scene.getObjectByName(n);o.parent.remove(o);this.arms[n]=o} this.gltf=g;
  },
  // نقشة تمويه بلوحة ألوان
  camo(cols){const n=I.touch?256:512,c=document.createElement('canvas');c.width=c.height=n;const x=c.getContext('2d'),d=x.createImageData(n,n),D=new Uint32Array(d.data.buffer),C=cols.map(h=>[h>>16,h>>8&255,h&255]);
    // ضجيج ناعم على شبكة مكررة: يُحسب الصف مرة ثم يُمزج أفقيًا
    const L=[5,7,9,24].map(s=>{const a=new Float32Array(s*s).map(Math.random),I0=new Uint8Array(n),F=new Float32Array(n);for(let i=0;i<n;i++){const u=i*s/n,k=Math.floor(u),f=u-k;I0[i]=k;F[i]=f*f*(3-2*f)}return{s,a,I0,F,r:new Float32Array(s+1),o:new Float32Array(n)}});
    for(let j=0;j<n;j++){for(const q of L){const{s,a,I0,F,r,o}=q,y=I0[j]*s,z=(I0[j]+1)%s*s,f=F[j];for(let k=0;k<s;k++)r[k]=a[y+k]+(a[z+k]-a[y+k])*f;r[s]=r[0];for(let i=0;i<n;i++){const k=I0[i];o[i]=r[k]+(r[k+1]-r[k])*F[i]}}
      const[A,B,E,W]=L.map(q=>q.o);for(let i=0;i<n;i++){const w=W[i]*.2,k=C[A[i]+w>.72?1:B[i]+w>.78?2:E[i]+w>.84?3:0],t=((i^j)&1?.93:1.02)*(.93+Math.random()*.12);D[j*n+i]=0xff000000|Math.min(255,k[2]*t)<<16|Math.min(255,k[1]*t)<<8|Math.min(255,k[0]*t)}}
    x.putImageData(d,0,0);return Gfx.tex(c,true)},
  // زغب القماش: لمعة خفيفة عند الزوايا المائلة على الأجهزة القادرة
  sheen(m){if(I.touch&&S.set.q<2)return;m.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <lights_fragment_end>','#include <lights_fragment_end>\n{float f=pow(1.-clamp(dot(normal,normalize(vViewPosition)),0.,1.),3.5);reflectedLight.indirectDiffuse*=1.+f*.55;reflectedLight.directDiffuse*=1.+f*.35;}')};m.customProgramCacheKey=()=>'sheen'},
  mats(o){const k=[o.cloth,o.vest,o.gear,o.scarf].join();if(this.cache[k])return this.cache[k];const F=this.fab||(this.fab={c:Gfx.img.fabric&&Gfx.tex(Gfx.img.fabric,true),n:Gfx.img.fabric_n&&Gfx.tex(Gfx.img.fabric_n),s:Gfx.img.skin&&Gfx.tex(Gfx.img.skin,true)});if(F.s)F.s.flipY=false;
    const sh=(h,f)=>{const c=new THREE.Color(h);const q={};c.getHSL(q);c.setHSL(q.h,q.s*.75,clamp(q.l*f,0,1));return c.getHex()},P=o.camo||[sh(o.cloth,1.4),sh(o.cloth,.75),sh(o.gear,1.15),sh(o.cloth,2)];
    const cm=this.camo(P);cm.repeat.set(1.2,1.2);const m={camo:new THREE.MeshStandardMaterial({map:cm,normalMap:F.n||null,roughness:.85,metalness:0,envMapIntensity:.8}),gear:new THREE.MeshStandardMaterial({map:F.c||null,normalMap:F.n||null,vertexColors:true,roughness:.84,metalness:0,envMapIntensity:.8}),skin:new THREE.MeshStandardMaterial({map:F.s||null,color:F.s?0xffffff:0xb98563,roughness:.62,envMapIntensity:.4})};
    if(F.n){m.camo.normalScale.set(.7,.7);m.gear.normalScale.set(.9,.9)}for(const q of[m.camo,m.gear])this.sheen(q); m.S={};for(const n of['camo','gear','skin']){m.S[n]=m[n].clone();if(n!=='skin')this.sheen(m.S[n]);m.S[n].skinning=true;m.S[n].opacity=.5} m.v=lin(o.vest);m.f=lin(o.scarf).multiplyScalar(.45);m.g={};return this.cache[k]=m},
  // ألوان السترة واللثام لكل زي
  tint(geo,m){if(!geo.attributes.color)return geo;const k=geo.uuid;if(m.g[k])return m.g[k];const g=geo.clone(),a=geo.attributes.color,c=new Float32Array(a.count*3);for(let i=0;i<a.count;i++){let r=a.getX(i),q=a.getY(i),b=a.getZ(i);if(a.normalized&&r>1){r/=255;q/=255;b/=255}if(r>.98&&q>.98){r=m.v.r*1.6;q=m.v.g*1.6;b=m.v.b*1.6}else if(r>.98){r=m.f.r;q=m.f.g;b=m.f.b}else{r*=2;q*=2;b*=2}c[i*3]=r;c[i*3+1]=q;c[i*3+2]=b}g.setAttribute('color',new THREE.BufferAttribute(c,3));return m.g[k]=g},
  // ألواح خشب حقيقية بإطار ومسامير
  crate(){const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d'),w=Gfx.img.wood_c;x.drawImage(w,0,0,512,512);x.fillStyle='rgba(196,150,96,.55)';x.globalCompositeOperation='multiply';x.fillStyle='#e6bf8a';x.fillRect(0,0,512,512);x.globalCompositeOperation='source-over';
    const bar=(X,Y,W,H)=>{x.save();x.shadowColor='rgba(0,0,0,.75)';x.shadowBlur=9;x.fillStyle='#b99468';x.fillRect(X,Y,W,H);x.restore();x.save();x.beginPath();x.rect(X,Y,W,H);x.clip();x.globalAlpha=.75;x.globalCompositeOperation='multiply';if(H>W){x.translate(X+W,Y);x.rotate(Math.PI/2);x.drawImage(w,0,60,512,60,0,0,H,W)}else x.drawImage(w,0,130,512,60,X,Y,W,H);x.restore()};
    bar(0,0,58,512);bar(454,0,58,512);bar(0,0,512,54);bar(0,458,512,54);x.fillStyle='rgba(30,26,22,.8)';for(const a of[29,483])for(const b of[27,485,100,412,256]){x.beginPath();x.arc(a,b,4,0,7);x.fill()}return c},
  arm(n,o){const m=this.mats(o),g=new THREE.Group();this.arms[n].traverse(q=>{if(q.isMesh){const n=q.material.name.replace(/_.*/,'');const h=new THREE.Mesh(this.tint(q.geometry,m),m[n]);g.add(h)}});
    // امتداد الكمّ خلف المرفق كي لا يظهر طرف مفتوح
    const e={rifleLeft:[-.19,-.049,.132],rifleRight:[.239,-.11,.235],pistolLeft:[-.168,-.055,.379],pistolRight:[.111,.015,.364]}[n],M=new Mesher().ball(...e,.069,.069,.069,0xffffff,'x').limb(e,[e[0]*1.5,e[1]-.34,e[2]+.12],.067,.085,0xffffff,'x'),b=M.build().children[0]||null;if(b){b.material=m.camo;g.add(b)}return g},
  build(o,gunId,att,camo){
    const m=this.mats(o),root=new THREE.Group(),b=THREE.SkeletonUtils.clone(this.gltf.scene);b.rotation.y=Math.PI;root.add(b);this.still(b);let sk=null;const L=[[],[]],bones={};
    b.traverse(q=>{if(q.isBone)bones[q.name]=q;if(q.isSkinnedMesh){let p=q;while(p&&!/^lod/.test(p.name))p=p.parent;const l=p&&p.name.startsWith('lod1')?1:0,n=q.material.name;if(!sk)sk=q.skeleton;else q.bind(sk,q.bindMatrix);q.geometry=this.tint(q.geometry,m);if(!q.geometry.boundingSphere||q.geometry.boundingSphere.radius<1.4)q.geometry.boundingSphere=new THREE.Sphere(V3(0,.9,0),1.6);q.material=m.S[n];q.castShadow=q.receiveShadow=true;L[l].push(q)}});
    const gun=buildGun(gunId,att,camo);gun.obj.traverse(q=>{if(q.isMesh)q.castShadow=true});b.getObjectByName('Grip').add(gun.obj);
    const mx=new THREE.AnimationMixer(b),A={};for(const n in this.clips){const a=A[n]=mx.clipAction(this.clips[n]);if(/death|hit/.test(n)){a.setLoop(THREE.LoopOnce);a.clampWhenFinished=true}}
    const s={root,inner:b,real:true,L,bones,mx,A,cur:null,muzzle:gun,skel:sk,last:V3(0,0,0),lod:-1,acc:0,sk:Math.random()*3|0};this.play(s,'idle',0);s.A.idle.time=rnd(3);mx.update(0);this.setLod(s,0);return s},
  setLod(s,l){if(s.lod===l)return;s.lod=l;s.L[0].forEach(q=>q.visible=l===0);s.L[1].forEach(q=>q.visible=l===1)},
  play(s,n,f=.2){if(s.cur===n)return;const a=s.A[n],p=s.cur&&s.A[s.cur],ph=p&&this.NAT[n]&&this.NAT[s.cur]?p.time/p.getClip().duration:0;a.reset();a.enabled=true;if(ph)a.time=ph*a.getClip().duration;a.setEffectiveWeight(1).setEffectiveTimeScale(1).play();if(p&&f)a.crossFadeFrom(p,f,false);else if(p)p.stop();s.cur=n},
  NAT:{walk:1.35,back:1.2,left:1.2,right:1.2,cwalk:1,run:3.3,sprint:5.2},
  pose(s,spd,pitch,crouch,dt,o={}){
    const c=G.cam.position,r=s.root.position,d=Math.hypot(c.x-r.x,c.z-r.z);{const D=S.set.q>1?26:15;this.setLod(s,d>D+(s.lod===1?-1.5:1.5)?1:0)}
    if(s.cur&&/death/.test(s.cur)&&!o.dead)s.cur=null,s.mx.stopAllAction();
    if(o.dead){if(!/death/.test(s.cur))this.play(s,o.back?'deathB':'deathF',.12)}
    else{const vx=r.x-s.last.x,vz=r.z-s.last.z,y=s.root.rotation.y,f=-(vx*Math.sin(y)+vz*Math.cos(y)),l=vx*Math.cos(y)-vz*Math.sin(y);let n;
      if(crouch)n=spd>.4?'cwalk':'caim';else if(spd<.35)n=o.reload?'reload':o.aim?'aim':'idle';else if(o.aim||spd<2)n=Math.abs(l)>Math.abs(f)*1.1?(l>0?'right':'left'):f<0?'back':'walk';else n=spd>4.2?'sprint':'run';
      if(n!==s.cur&&(G.time-(s.sw||0)>.16||G.time<s.sw)){s.sw=G.time;this.play(s,n,.2)}if(this.NAT[s.cur])s.A[s.cur].setEffectiveTimeScale(clamp(spd/this.NAT[s.cur],.6,2.4))}
    if(this.NAT[s.cur]&&!o.dead){const a=s.A[s.cur];s.ph=(Math.floor((s.ph||0)/6.28318)+a.time/a.getClip().duration)*6.28318;if(s.ph<(s.p0||0)-.5)s.ph+=6.28318;s.p0=s.ph}
    s.last.copy(r);s.acc+=dt;s.sk++;
    // جندي بعيد خارج مجال النظر لا تُحسب عظامه ولا يُرسم
    const see=this.seen(r,d);if(s.inner.visible!==see)s.inner.visible=see;if(!see)return;s.inner.hold=false;const far=d>45||c.y-r.y>30||G.state==='play'&&(-(r.x-c.x)*Math.sin(G.look.yaw)-(r.z-c.z)*Math.cos(G.look.yaw))<-3;if(far&&s.sk%3){s.inner.hold=true;return}// الخالط لا يكتب القيم الثابتة من جديد: تُعاد العظام المعدّلة إلى أصلها قبل التحديث كي لا يتراكم التعديل
    const K=s.ik||(s.ik=this.IK.map(n=>({b:s.bones[n],q:s.bones[n].quaternion.clone()})));for(const k of K)k.b.quaternion.copy(k.q);s.mx.update(s.acc);s.acc=0;for(const k of K)k.q.copy(k.b.quaternion);
    // العمود الفقري يلتفت نحو الهدف ضمن حدود طبيعية، ويعود بنعومة حين يختفي
    s.ld=o.ld||0;s.am=lerp(s.am||0,o.aim||crouch?1:0,1-Math.exp(-8*Math.min(.1,dt*3)));s.tw=lerp(s.tw||0,o.dead?0:clamp(o.tw||0,-.6,.6),1-Math.exp(-7*Math.min(.1,dt*3)));
    if(!o.dead&&s.cur==='idle'&&d<30){const q=Math.sin(G.time*1.55+(s.bp||(s.bp=(s.sd=(Sol.bs=(Sol.bs||0)+1)*2.399)%6.283)));s.bones.Spine1.rotateX(-.012*q);s.bones.Spine2.rotateX(-.014*q);s.bones.LeftShoulder.rotateZ(.012*q);s.bones.RightShoulder.rotateZ(-.012*q)}
    if(!o.dead&&(s.am>.01||Math.abs(s.tw)>.01||o.fl)){const b=s.bones.Spine1,a=(pitch+(crouch?.06:.11))*s.am+Math.abs(o.fl||0)*.34;b.parent.updateWorldMatrix(true,false);const pq=b.parent.getWorldQuaternion(this.q1||(this.q1=new THREE.Quaternion())),ax=tmp.set(Math.cos(s.root.rotation.y),0,-Math.sin(s.root.rotation.y)),R=(this.q2||(this.q2=new THREE.Quaternion())).setFromAxisAngle(ax,a),ip=(this.q3||(this.q3=new THREE.Quaternion())).copy(pq).invert();b.quaternion.premultiply(ip.multiply(R).multiply(pq));if(o.fl||s.tw)b.rotateY((o.fl||0)*.42+s.tw)}
    if(!o.dead&&d<16&&spd<2.6)this.feet(s,r)
  },
  IK:['Spine1','Spine2','LeftShoulder','RightShoulder','LeftUpLeg','LeftLeg','LeftFoot','RightUpLeg','RightLeg','RightFoot'],
  // القدمان على الأرض الحقيقية: شعاع تحت كل قدم، نزول محدود للحوض على الدرج، وثني الركبة بمفصلين
  feet(s,r){
    s.root.updateMatrixWorld(true);const W=G.map,B=s.bones,t=this.ft||(this.ft={H:new THREE.Vector3(),K:new THREE.Vector3(),A:new THREE.Vector3(),T:new THREE.Vector3(),x:new THREE.Vector3(),u:new THREE.Vector3(),q:new THREE.Quaternion(),w:new THREE.Quaternion(),p:new THREE.Quaternion(),f:[0,0]});
    ['Left','Right'].forEach((n,i)=>{const e=B[n+'Foot'].matrixWorld.elements;t.f[i]=clamp(W.floor(e[12],e[14],r.y+.02,.03,.42)-r.y,-.42,.42)});
    const pe=clamp(Math.min(t.f[0],t.f[1]),-.2,0)-(s.ld||0)*.24;s.pe=lerp(s.pe||0,pe,.25);if(Math.abs(s.pe)<.004&&Math.abs(t.f[0])+Math.abs(t.f[1])<.02){s.inner.position.y=0;return}s.inner.position.y=s.pe;s.root.updateMatrixWorld(true);
    const rot=(b,q)=>{b.parent.getWorldQuaternion(t.p);b.quaternion.premultiply(t.q.copy(t.p).invert().multiply(q).multiply(t.p));b.updateMatrixWorld(true)};
    ['Left','Right'].forEach((n,i)=>{const lift=clamp(t.f[i]-s.pe,-.1,.42);if(Math.abs(lift)<.012)return;const U=B[n+'UpLeg'],L=B[n+'Leg'],F=B[n+'Foot'];const fq=F.getWorldQuaternion(t.fq||(t.fq=new THREE.Quaternion()));U.getWorldPosition(t.H);L.getWorldPosition(t.K);F.getWorldPosition(t.A);t.T.copy(t.A);t.T.y+=lift;
      const a=t.H.distanceTo(t.K),b=t.K.distanceTo(t.A),c=Math.min(a+b-.004,t.H.distanceTo(t.T)),g0=Math.acos(clamp((a*a+b*b-t.H.distanceToSquared(t.A))/(2*a*b),-1,1)),g1=Math.acos(clamp((a*a+b*b-c*c)/(2*a*b),-1,1));t.x.copy(t.K).sub(t.H).cross(t.u.copy(t.A).sub(t.K));if(t.x.lengthSq()<1e-8)t.x.set(Math.cos(s.root.rotation.y),0,-Math.sin(s.root.rotation.y));t.x.normalize();rot(L,t.w.setFromAxisAngle(t.x,g0-g1));
      F.getWorldPosition(t.A);rot(U,t.w.setFromUnitVectors(t.u.copy(t.A).sub(t.H).normalize(),t.K.copy(t.T).sub(t.H).normalize()));
      // السطوح كلها أفقية: تبقى القدم على ميلها الأصلي بالنسبة إلى الأرض
      F.parent.getWorldQuaternion(t.p);F.quaternion.copy(t.p.invert().multiply(fq));F.updateMatrixWorld(true)})},
  seen(r,d){if(G.state!=='play'||d<30||Math.abs(G.look.pitch)>.5)return true;const c=G.cam.position,Y=G.look.yaw,x=r.x-c.x,z=r.z-c.z,f=-x*Math.sin(Y)-z*Math.cos(Y),l=Math.abs(x*Math.cos(Y)-z*Math.sin(Y));return f>0&&l<f*Math.tan(G.cam.fov*.0087266)*G.cam.aspect*1.15+4},
  // العظام المخفية تبقى خارج تحديث المصفوفات
  still(b){const f=b.updateMatrixWorld;b.updateMatrixWorld=function(q){if(this.visible&&!this.hold)f.call(this,q)}},
  free(s){s.mx.stopAllAction();s.mx.uncacheRoot(s.inner);if(s.skel.boneTexture)s.skel.dispose()}
};
