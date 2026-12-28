'use strict';
// ليل النيون: نتوءات دقيقة، غرف خلف النوافذ، ظلال تلامس، لافتات وأضواء، أرض مبللة عاكسة، مطر على كرت الشاشة، هالات ومخاريط ضوء
const Neon={
  // قيم مشتركة بين كل الخامات: ضجيج، انعكاس، بلل، سقوف
  U:{nz:{value:null},rf:{value:null},rm:{value:new THREE.Matrix4()},rk:{value:0},wet:{value:0},tm:{value:0},rt:{value:null},rb:{value:new THREE.Vector2(1,1)},nt:{value:0},du:{value:new THREE.Color(.3,.24,.17)}},
  mats:[],
  // ——— صورة الضجيج المتكررة: حبيبات (ر)، بقع واسعة (خ)، ميل السطح (ز، ش) ———
  noise(){
    const n=256,h=new Float32Array(n*n),b=new Float32Array(n*n),lay=(o,ss)=>{let m=1,w=0;for(const s of ss){const v=new Float32Array(s*s).map(()=>Math.random());for(let j=0;j<n;j++)for(let i=0;i<n;i++){const u=i/n*s,t=j/n*s,I=u|0,J=t|0,f=u-I,g=t-J,F=f*f*(3-2*f),Q=g*g*(3-2*g),A=(p,q)=>v[(q%s)*s+p%s];o[j*n+i]+=m*lerp(lerp(A(I,J),A(I+1,J),F),lerp(A(I,J+1),A(I+1,J+1),F),Q)}w+=m;m*=.62}for(let i=0;i<n*n;i++)o[i]/=w};
    lay(h,[128,64,32]);lay(b,[4,8,16,32]);const d=new Uint8Array(n*n*4),H=(i,j)=>h[((j+n)%n)*n+(i+n)%n],c=v=>clamp(v*255,0,255);
    for(let j=0;j<n;j++)for(let i=0;i<n;i++){const q=(j*n+i)*4;d[q]=c((h[j*n+i]-.5)*1.5+.5);d[q+1]=c((b[j*n+i]-.5)*1.9+.5);d[q+2]=c((H(i-1,j)-H(i+1,j))*1.3+.5);d[q+3]=c((H(i,j-1)-H(i,j+1))*1.3+.5)}
    const t=new THREE.DataTexture(d,n,n,THREE.RGBAFormat);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.magFilter=THREE.LinearFilter;t.minFilter=THREE.LinearMipmapLinearFilter;t.generateMipmaps=true;t.anisotropy=I.touch?1:8;t.needsUpdate=true;return t},
  black(){const t=new THREE.DataTexture(new Uint8Array([0,0,0,255]),1,1,THREE.RGBAFormat);t.needsUpdate=true;return t},
  HEAD:`uniform sampler2D nz,rf,rt;uniform mat4 rm;uniform vec2 rb;uniform float rk,wet,tm,nt;uniform vec3 du;varying vec3 vP,vG;varying vec2 vU;
    vec2 nH(vec2 p){vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));q+=dot(q,q.yzx+33.33);return fract((q.xx+q.yz)*q.zy);}
    float nOpen(vec2 p){return 1.-texture2D(rt,p/rb*.5+.5).r;}
    vec2 nDrops(vec2 p){vec2 c=floor(p),r=nH(c),e=fract(p)-.5-(r-.5)*.5;float d=length(e),a=.08+r.x*.26;return r.y>.35&&d<a?e/a:vec2(0.);}
    vec2 nRings(vec2 p){vec2 o=vec2(0.);for(int i=0;i<2;i++){float k=1.7+float(i)*1.3;vec2 q=p*k+float(i)*7.3,c=floor(q);vec2 r=nH(c+float(i)*31.);float T=tm*(.9+r.x*.5)+r.y*9.,f=fract(T);r=nH(c+floor(T)*17.);vec2 e=q-c-.35-r*.3;float d=length(e),R=f*.34;o+=e/max(d,.02)*sin((d-R)*30.)*smoothstep(.1,0.,abs(d-R))*(1.-f);}return o;}\n`,
  // ما يضاف بعد حساب الميل والخشونة، لكل نوع سطح
  BODY:{
    1:`float nD=length(vViewPosition),nF=1./(1.+nD*nD*.012),nG=smoothstep(.7,.95,vG.y)*step(vP.y,.12)*step(-.3,vP.y);
      vec4 n1=texture2D(nz,vP.xz*.42),n2=texture2D(nz,vP.xz*.031+.37);float nO=nOpen(vP.xz)*wet*nG,nPud=smoothstep(.5,.56,n2.g+(n1.r-.5)*.05*nF)*nO;
      diffuseColor.rgb*=mix(1.,.68+n1.r*.62,nF*nG)*mix(1.,.76+n2.g*.46,nG);diffuseColor.rgb*=mix(1.,.46,nO)*mix(1.,.55,nPud);
      vec2 nV=(n1.ba*2.-1.)*nF*mix(mix(.3,.13,nO),.0,nPud)*nG;
      #ifndef LQ
      if(nO>.05&&nD<11.)nV+=nRings(vP.xz)*.13*mix(.2,1.,nPud)*smoothstep(11.,3.,nD)*nO;
      #endif
      normal=normalize(mix(normal,geometryNormal,max(nPud,nO*.55))+(viewMatrix*vec4(nV.x,0.,nV.y,0.)).xyz);roughnessFactor=mix(roughnessFactor*(.9+n1.r*.2),mix(.4+(1.-nF)*.12,.07,nPud),nO);`,
    2:`float nD=length(vViewPosition),nF=1./(1.+nD*nD*.009);vec3 nA=abs(vG);vec2 nQ=nA.y>.5?vP.xz:nA.x>.5?vP.zy:vP.xy;vec4 n1=texture2D(nz,nQ*.5),n2=texture2D(nz,nQ*.06+.21);
      vec2 nV=(n1.ba*2.-1.)*nF*.13;vec3 nW=nA.y>.5?vec3(nV.x,0.,nV.y):nA.x>.5?vec3(0.,nV.y,nV.x):vec3(nV.x,nV.y,0.);
      diffuseColor.rgb*=mix(1.,.86+n1.r*.28,nF)*(.88+n2.g*.24);float nU=smoothstep(.75,.95,vG.y);
      float nK=smoothstep(1.15,0.,vP.y+(n2.g-.5)*.7)*(1.-nU)*step(-.2,vP.y);diffuseColor.rgb=mix(diffuseColor.rgb,du*(.7+n1.r*.6),nK*.42);
      float nO=wet*nU*nOpen(vP.xz)*step(vP.y,2.5);
      normal=normalize(normal+(viewMatrix*vec4(nW*(1.-nO*.6),0.)).xyz);diffuseColor.rgb*=1.-nO*.45-wet*(1.-nU)*.12;roughnessFactor=mix(roughnessFactor,.18+n2.g*.3,nO)*(1.-wet*(1.-nU)*.2);`,
    3:`float nD=length(vViewPosition);vec4 n1=texture2D(nz,(vP.xz+vP.y)*.8);roughnessFactor=clamp(roughnessFactor*(.82+n1.r*.36),.05,1.);
      #ifndef LQ
      float nO=smoothstep(.62,.9,vG.y)*wet*smoothstep(10.,3.,nD);if(nO>.01){vec2 e=nDrops(vP.xz*DROP);vec3 dn=(viewMatrix*vec4(e.x,0.,e.y,0.)).xyz*nO*1.1;normal=normalize(normal+dn*.5);
      #ifdef CLEARCOAT
      clearcoatNormal=normalize(clearcoatNormal+dn);
      #endif
      }
      #endif`},
  // الانعكاس المستوي: حادّ في البرك، ممدود وناعم خارجها، ويقوى نحو البعيد
  REFL:`if(rk*nO>.02){vec4 q=rm*vec4(vP,1.);vec2 c=q.xy/q.w+nV*vec2(.05,.11)*mix(.45,1.,nPud);float r=1.-nPud,j=(n1.r-.5)*r;vec3 s=vec3(0.);float w=0.;
      for(int i=0;i<TAPS;i++){float f=(float(i)+.5+j)/float(TAPS)*2.-1.,g=1.-f*f*.7;s+=min(texture2D(rf,clamp(c+vec2(j*.012*r,f*(.003+.08*r)),.002,.998),r*2.8).rgb,vec3(5.))*g;w+=g;}
      float a=1.-clamp(dot(normalize(vViewPosition),normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz)),0.,1.),F=mix(.1,.95,a*a*a);gl_FragColor.rgb=mix(gl_FragColor.rgb,s/w,clamp(F*mix(.72,1.12,nPud),0.,1.)*rk*nO);}\n`,
  // غرفة أو محل خلف الزجاج: شعاع النظر يقطع صندوقًا وهميًا داخل الجدار
  ROOM:`vec2 rS=vColor.rg*8.;float rI=floor(vColor.b*16.+.5),rA=step(7.5,rI);rI-=rA*8.;vec3 rN=vG;float main=rA>.5?abs(rN.x):abs(rN.z);diffuseColor.rgb=vec3(.012);roughnessFactor=.04;metalnessFactor=0.;
      vec3 rT=vec3(rN.z,0.,-rN.x),rV=normalize(vP-cameraPosition),rd=vec3(dot(rV,rT),rV.y,-dot(rV,rN)),ro=vec3(vU,0.),og=floor((vP-rT*vU.x-vec3(0.,vU.y,0.))*2.+.5);
      vec2 h1=nH(og.xz+og.y*7.),h2=nH(og.zx*1.7+og.y*3.+11.),bd=min(vU,rS-vU);float edge=min(bd.x,bd.y),shop=step(1.5,rI);vec3 rC=vec3(0.);
      if(main<.5||edge<.045||(shop<.5&&abs(vU.x-rS.x*.5)<.022)){diffuseColor.rgb=vec3(.05,.045,.04);roughnessFactor=.6;}
      else if(rI>2.5){float s=fract(vU.y*9.);diffuseColor.rgb=mix(vec3(.10,.11,.115),vec3(.2,.2,.19),smoothstep(0.,.5,s)*smoothstep(1.,.6,s))*(.75+h1.x*.5)*(vU.y<.12?.4:1.);roughnessFactor=.5;metalnessFactor=.6;normal=normalize(normal+(viewMatrix*vec4(0.,(s-.5)*.7,0.,0.)).xyz);if(abs(vU.x-rS.x*.5)<.14&&abs(vU.y-.5)<.03)diffuseColor.rgb*=.2;}
      else{vec3 lo=shop>.5?vec3(-.25,-.02,0.):vec3(-.9,-.95,0.),hi=shop>.5?vec3(rS.x+.25,rS.y+.35,3.4):vec3(rS.x+.9,rS.y+.55,2.6+h2.y*1.2);
        rd.z=max(rd.z,.001);vec3 t3=(mix(lo,hi,step(0.,rd))-ro)/(rd+vec3(1e-5)*(step(0.,rd)*2.-1.));float t=min(t3.x,min(t3.y,t3.z));vec3 p=ro+rd*t;
        float on=shop>.5?1.:step(h1.x,mix(.35,.62,nt));vec3 lc=shop>.5?mix(vec3(1.,.78,.5),vec3(.78,.93,1.),step(.6,h2.x)):h1.y<.16?vec3(.35,.6,1.)*(.8+.2*sin(tm*7.+h1.x*40.)*sin(tm*2.3)):mix(vec3(1.,.66,.34),vec3(1.,.86,.62),h2.x);
        vec3 wl=mix(vec3(.62,.5,.38),vec3(.36,.5,.5),step(.5,h2.y)),al=wl;float yy=p.y-lo.y;
        if(t==t3.y)al=rd.y<0.?vec3(.26,.17,.1)*(.8+.4*step(.5,fract(p.x*2.))):vec3(.75);
        else if(shop>.5){float sx=t==t3.z?p.x:p.z,rw=floor(yy/.44),ry=fract(yy/.44),cw=floor(sx/.17);vec2 g=nH(vec2(cw+og.x*3.,rw+og.z*5.+(t==t3.z?0.:9.)));float gx=fract(sx/.17);
          al=ry<.09?vec3(.55,.42,.3):ry<.34+g.x*.5&&gx>.06&&gx<.94&&g.y>.12?mix(mix(vec3(.62,.2,.12),vec3(.75,.55,.25),fract(g.y*7.)),mix(vec3(.16,.34,.36),vec3(.7,.66,.56),fract(g.y*13.)),step(.55,fract(g.y*3.7)))*(.5+.6*gx*(1.4-gx))*(.6+.6*ry):wl*.22;}
        else if(t==t3.z){float u=(p.x-lo.x)/(hi.x-lo.x);if(h2.x>.45&&u>.55&&u<.83&&yy>1.25&&yy<1.95)al=(yy>1.3&&yy<1.9&&u>.57&&u<.81)?.5+.5*cos(6.283*(h1.x+vec3(0.,.3,.6))+yy*5.):vec3(.12);if(u>.1&&u<.38&&yy<2.05&&h2.y>.4)al=vec3(.2,.13,.08);}
        vec3 lp=vec3(rS.x*.5,hi.y-.15,hi.z*.5);float ld=dot(p-lp,p-lp);rC=al*lc*(1.5/(1.+ld*.32));if(t==t3.y&&rd.y>0.)rC+=lc*3.*smoothstep(.26,.12,length(p.xz-lp.xz));
        float tz=(shop>.5?1.7:1.5)/rd.z;if(tz<t){vec3 q=ro+rd*tz;float qy=q.y-lo.y;
          if(shop>.5){if(qy<.95&&q.x>rS.x*.18)rC=(qy>.88?vec3(.5,.36,.22):vec3(.17,.1,.06)*(.7+.5*step(.06,fract(q.x*1.6)))*(.5+qy*.6))*lc*.8;}else if(h2.y<.45&&qy<.78&&q.x<rS.x*.7)rC=vec3(.16,.1,.06)*lc*(qy>.7?1.6:.7);
          float px=q.x-rS.x*(.3+h2.x*.4)-sin(tm*.5+h1.y*30.)*.03,hd=length(vec2(px,qy-1.6)*vec2(1.,.86)),bo=max(abs(px)-(.21-.05*smoothstep(1.1,1.45,qy)),qy-1.45);
          if(h2.x+h1.y*.3>.86&&(hd<.115||bo<0.)&&(shop<.5||qy>.95))rC=mix(vec3(.05,.045,.05),vec3(.2,.1,.09),step(.5,h2.y))*lc*(hd<.115?1.5:.8);}
        if(shop<.5&&h2.y>.72){float cx=abs(ro.x+rd.x*.12/rd.z-rS.x*.5)/rS.x;if(cx>.5*h1.y*.7){float f=.6+.4*sin((ro.x+rd.x*.12/rd.z)*58.+sin(vU.y*3.));rC=mix(vec3(.75,.3,.2),vec3(.8,.68,.5),h1.x)*f*lc*.42;}}
        rC*=on>.5?mix(.5,shop>.5?.95:1.25,nt):mix(.1,.03,nt);}
      totalEmissiveRadiance+=rC;`,
  patch(m,k,drop=26){
    if(!this.U.nz.value){this.U.nz.value=this.noise();this.U.rf.value=this.U.rt.value=this.bk=this.black()}
    const U=this.U;m.userData.nk=k;if(m.clearcoat&&I.touch&&S.set.q<2){m.userData.cc=m.clearcoat;m.clearcoat=0}m.userData.nd=drop;this.mats.push(m);
    m.onBeforeCompile=s=>{Object.assign(s.uniforms,U);const q=S.set.q;s.defines=s.defines||{};
      s.vertexShader='varying vec3 vP,vG;varying vec2 vU;\n'+s.vertexShader.replace('#include <fog_vertex>','#include <fog_vertex>\nvP=(modelMatrix*vec4(transformed,1.)).xyz;vG=normalize(mat3(modelMatrix)*objectNormal);vU=uv;');
      let f=(q?'':'#define LQ\n')+`#define TAPS ${q>1?7:4}\n#define DROP ${drop.toFixed(1)}\n`+this.HEAD+s.fragmentShader;
      f=f.replace(k===5?'#include <emissivemap_fragment>':'#include <clearcoat_normal_fragment_maps>',x=>x+'\n'+(k===5?this.ROOM:this.BODY[k])+'\n');
      if(k===1&&q)f=f.replace('#include <tonemapping_fragment>',x=>this.REFL+x);s.fragmentShader=f};
    m.customProgramCacheKey=()=>'nx'+k+'_'+S.set.q+'_'+drop;return m},
  // ——— اللافتات: نص نيون على لوح داكن ———
  NAMES:[['عطور الريحان','#ff4fa0'],['مقهى الميناء','#ffb23e'],['أقمشة سمر','#3fd9ff'],['خبز التنّور','#ff7a36'],['ساعات العقرب','#7dff9c'],['بهارات الشرق','#ff4b3e'],['صيدلية الليل','#4dffb8'],['فندق المرسى','#b18cff'],
    ['مخزن 7','#ffb23e'],['الرصيف السابع','#3fd9ff'],['ورشة الرافعات','#ff7a36'],['ممنوع الدخول','#ff3b3b'],['محطة الجنوب','#3fd9ff'],['تذاكر','#7dff9c'],['مقهى القطار','#ff4fa0'],['رصيف 1','#ffb23e']],
  sheet(){const c=document.createElement('canvas');c.width=c.height=1024;const x=c.getContext('2d');x.textAlign='center';x.textBaseline='middle';x.lineJoin='round';
    this.NAMES.forEach(([t,h],i)=>{const X=(i%2)*512,Y=(i>>1)*128;x.save();x.beginPath();x.rect(X,Y,512,128);x.clip();x.fillStyle='#07090c';x.fillRect(X,Y,512,128);
      const box=()=>{x.beginPath();const a=X+13,b=Y+13,w=486,k=102,r=22;x.moveTo(a+r,b);x.arcTo(a+w,b,a+w,b+k,r);x.arcTo(a+w,b+k,a,b+k,r);x.arcTo(a,b+k,a,b,r);x.arcTo(a,b,a+w,b,r);x.closePath();x.stroke()};
      x.shadowColor=h;x.shadowBlur=20;x.strokeStyle=h;x.lineWidth=5;box();x.font='700 62px Changa, sans-serif';x.fillStyle=h;x.fillText(t,X+256,Y+70,440);x.fillText(t,X+256,Y+70,440);
      x.shadowBlur=0;x.globalAlpha=.6;x.fillStyle='#fff';x.fillText(t,X+256,Y+70,440);x.lineWidth=1.6;x.strokeStyle='#fff';box();x.restore()});
    const t=Gfx.tex(c,true);t.wrapS=t.wrapT=THREE.ClampToEdgeWrapping;return t},
  // ——— ما يُبنى مع كل خريطة ———
  world(W){
    const T=W.theme,U=this.U,nt=T.night?1:0;U.nt.value=nt;U.wet.value=T.wet||0;U.du.value.copy(lin(T.gnd)).multiplyScalar(nt?.7:1.1);
    const M=Mats.cache;if(M){M.glow.color.setScalar(nt?2.4:1);M.neon.color.setScalar(nt?1.9:.75)}
    // خريطة السقوف: أين يصل المطر
    if(W.X<50){const k=4,w=Math.round(W.X*2*k),h=Math.round(W.Z*2*k),d=new Uint8Array(w*h*4);for(const[x0,x1,y0,y1,z0,z1]of W.tops){const a=clamp(Math.floor((x0+W.X)*k),0,w),b=clamp(Math.ceil((x1+W.X)*k),0,w),c=clamp(Math.floor((z0+W.Z)*k),0,h),e=clamp(Math.ceil((z1+W.Z)*k),0,h),g=clamp(y1/16*255,0,255);for(let j=c;j<e;j++)for(let i=a;i<b;i++){const q=(j*w+i)*4;if(y0>1.8&&y0<9)d[q]=255;if(g>d[q+1])d[q+1]=g}}
      const t=new THREE.DataTexture(d,w,h,THREE.RGBAFormat);t.magFilter=t.minFilter=THREE.LinearFilter;t.needsUpdate=true;W.roofT=t;U.rt.value=t;U.rb.value.set(W.X,W.Z)}else U.rt.value=this.bk;
    const g=W.group,sg=W.neons=W.neons||[],lp=W.lamps||[];
    if(nt){this.halos(W);if(lp.length)this.cones(W)}
    if(T.rain)this.rain(W);
    // أضواء حقيقية تتنقل بين أقرب المصادر إلى اللاعب بلا قفزات
    W.pool=[];const add=(n,src,I,D)=>{for(let i=0;i<Math.min(n,src.length);i++){const l=new THREE.PointLight(0xffffff,0,D,1.7);g.add(l);W.pool.push({l,src,I,cur:null,k:0})}};
    const hi=S.set.q>1||S.set.q&&!I.touch;if(nt){add(hi?4:2,sg.filter(s=>s.on),hi?1.15:.95,9);add(hi?4:2,lp.map(p=>({p,c:lin(0xffbe78)})),2.1,14)}
  },
  halos(W){
    const L=[];for(const s of W.neons)if(s.on)L.push([s.p,s.c,s.w*1.05,.26]);for(const p of W.lamps||[])L.push([p,lin(0xffc27a),1.7,.5]);if(!L.length)return;
    const P=[],C=[],Q=[],I=[];L.forEach(([p,c,r,a],i)=>{for(const q of[[-1,-1],[1,-1],[1,1],[-1,1]]){P.push(...p);C.push(c.r*a,c.g*a,c.b*a);Q.push(q[0],q[1],r)}const o=i*4;I.push(o,o+1,o+2,o,o+2,o+3)});
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('c',new THREE.Float32BufferAttribute(C,3));g.setAttribute('q',new THREE.Float32BufferAttribute(Q,3));g.setIndex(I);
    const m=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,vertexShader:'attribute vec3 c,q;varying vec3 k;varying vec2 v;void main(){vec4 p=modelViewMatrix*vec4(position,1.);float d=-p.z;p.xy+=q.xy*q.z*vec2(1.25,1.);p.z+=min(.5,d*.2);v=q.xy;k=c*smoothstep(1.5,9.,d)*(1.-smoothstep(60.,95.,d));gl_Position=projectionMatrix*p;}',fragmentShader:'varying vec3 k;varying vec2 v;void main(){float a=max(0.,1.-length(v));gl_FragColor=vec4(k*a*a*a,1.);}'}));
    m.frustumCulled=false;m.renderOrder=8;W.group.add(m)},
  cones(W){
    const P=[],K=[],N=[],h=4.35,r=2.3,n=24;for(const l of W.lamps)for(let i=0;i<n;i++){const a=i/n*6.2832,b=(i+1)/n*6.2832,v=(t,u)=>{const R=.22+(r-.22)*u;P.push(l[0]+Math.cos(t)*R,l[1]+.1-h*u,l[2]+Math.sin(t)*R);K.push(u);N.push(Math.cos(t),.4,Math.sin(t))};v(a,0);v(a,1);v(b,1);v(a,0);v(b,1);v(b,0)}
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));g.setAttribute('k',new THREE.Float32BufferAttribute(K,1));
    const m=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,vertexShader:'attribute float k;varying float u;varying vec3 n,v;void main(){u=k;n=normalMatrix*normal;vec4 p=modelViewMatrix*vec4(position,1.);v=-p.xyz;gl_Position=projectionMatrix*p;}',fragmentShader:'varying float u;varying vec3 n,v;void main(){float e=abs(dot(normalize(n),normalize(v))),d=length(v);gl_FragColor=vec4(vec3(1.,.72,.4)*pow(e,1.8)*pow(1.-u,1.5)*.2*smoothstep(2.,8.,d),1.);}'}));
    m.layers.set(1);m.renderOrder=7;W.group.add(m)},
  // ——— المطر: 2600 قطرة تتحرك في معالج الرسوم ———
  rain(W){
    const n=2600,P=new Float32Array(n*12),Q=new Float32Array(n*8),I=new Uint16Array(n*6);for(let i=0;i<n;i++){const a=[rnd(0,30),rnd(0,16),rnd(0,30)];for(let j=0;j<4;j++){P.set(a,(i*4+j)*3);Q.set([j%2?1:-1,j>1?1:0],(i*4+j)*2)}I.set([0,1,2,1,3,2].map(k=>k+i*4),i*6)}
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(P,3));g.setAttribute('q',new THREE.BufferAttribute(Q,2));g.setIndex(new THREE.BufferAttribute(I,1));
    const c=lin(W.theme.hor).lerp(new THREE.Color(.75,.85,.95),.6);
    const m=W.fall=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,uniforms:{tm:this.U.tm,rt:this.U.rt,rb:this.U.rb,c:{value:c}},
      vertexShader:`attribute vec2 q;uniform float tm;uniform sampler2D rt;uniform vec2 rb;varying float a;varying vec2 v;void main(){vec3 b=vec3(30.,16.,30.),w=vec3(-1.6,-15.-fract(position.x*7.)*4.,.7),o=position+w*tm;vec3 p=mod(o-cameraPosition+b*.5,b)-b*.5+cameraPosition;p.y+=2.;
        float d=distance(p,cameraPosition),h=texture2D(rt,p.xz/rb*.5+.5).g*16.;if(d<3.||p.y<h||p.y<0.){gl_Position=vec4(2.,2.,2.,1.);return;}
        vec3 u=normalize(w),s=normalize(cross(u,p-cameraPosition));p+=s*q.x*(.0022+d*.00042)-u*q.y*.27;v=q;a=smoothstep(3.,4.6,d)*(1.-smoothstep(11.,15.,d));gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);}`,
      fragmentShader:'uniform vec3 c;varying float a;varying vec2 v;void main(){gl_FragColor=vec4(c,a*.34*(1.-v.y*.8)*(1.-v.x*v.x*.6));}'}));m.frustumCulled=false;m.layers.set(1);m.renderOrder=9;W.group.add(m);this.drops()},
  drops(){const W=G.map,k=S.set.rain;if(W&&W.fall&&W.theme.rain){W.fall.visible=k>0;W.fall.geometry.setDrawRange(0,(k>1?2600:1000)*6)}},
  // ——— ظلال التلامس: مستوى واحد لكل جسم ———
  contact(){
    const n=64,g=new THREE.InstancedBufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute([-1,0,-1,-1,0,1,1,0,1,1,0,-1],3));g.setIndex([0,1,2,0,2,3]);
    const A=k=>{const a=new THREE.InstancedBufferAttribute(new Float32Array(n*4),4);a.setUsage(THREE.DynamicDrawUsage);g.setAttribute(k,a);return a};this.cA=A('A');this.cB=A('B');this.cC=A('C');
    const m=this.cm=new THREE.Mesh(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-3,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,
      vertexShader:'attribute vec4 A,B,C;varying vec2 p;varying vec4 b,c;void main(){b=B;c=C;vec2 q=position.xz*(B.xy+.7);p=q;float s=sin(A.w),k=cos(A.w);gl_Position=projectionMatrix*viewMatrix*vec4(A.x+q.x*k+q.y*s,A.y+.022,A.z-q.x*s+q.y*k,1.);}',
      // b: نصف العرض، نصف الطول، النوع، الشدة
      fragmentShader:`varying vec2 p;varying vec4 b,c;float S(vec2 o,float r){vec2 e=(p-o)/r;return exp(-dot(e,e)*2.2);}void main(){vec2 e=max(abs(p)-b.xy*.55,0.)/(b.xy*.45+.5);float o=exp(-dot(e,e)*3.6),d=o*.42,w=0.;
        if(b.z<.5){w=S(vec2(-.13,.06),.17)+S(vec2(.13,-.08),.17);}
        else if(b.z<1.5){for(int i=0;i<4;i++){float x=i<2?-2.95:2.95;x+=mod(float(i),2.)<.5?-.62:.62;w+=S(vec2(x,.86),.42)+S(vec2(x,-.86),.42);}d=o*.62;}
        else{w=S(vec2(-b.x*.75,-b.y*.7),.3)+S(vec2(b.x*.75,-b.y*.7),.3)+S(vec2(-b.x*.75,b.y*.7),.3)+S(vec2(b.x*.75,b.y*.7),.3);}
        float k=(1.-(1.-d)*(1.-clamp(w,0.,1.)*.62))*b.w;vec2 z=abs(p)/(b.xy+.7);float q=max(0.,1.-dot(z,z));gl_FragColor=vec4(c.rgb*q*q*(.5+.5*(1.-o)),k*smoothstep(1.,.75,max(z.x,z.y)));}`}));
    m.frustumCulled=false;m.renderOrder=5;G.scene.add(m)},
  put(i,x,y,z,r,w,l,t,s,c){this.cA.setXYZW(i,x,y,z,r);this.cB.setXYZW(i,w,l,t,s);this.cC.setXYZW(i,c?c.r:0,c?c.g:0,c?c.b:0,0)},
  RED:new THREE.Color(.34,.035,.02),
  // ——— كل إطار ———
  step(t,dt){
    const W=G.map,U=this.U;U.tm.value=t%900;if(!this.cm)this.contact();
    let n=0;const nt=W.theme.night;for(const c of W.cars||[])this.put(n++,c.x,.013,c.z,0,4.4,1.3,1,.95,nt&&c.g);
    for(const a of G.actors){if(n>62)break;if(!a.alive||G.glide&&a.me||!a.me&&!a.root.visible)continue;const f=W.floor(a.pos.x,a.pos.z,a.pos.y+.1,.1),h=a.pos.y-f;if(h>1.6)continue;const s=a.scale||1,b=a.look&&a.look.bot,k=1-h/1.6;this.put(n++,a.pos.x,f,a.pos.z,a.yaw,(b===4?1:.34)*s,(a.prone?.95:b===4?1.05:.34)*s,b===4?2:0,(a.me?.6:.95)*k,b&&nt?this.RED:null)}
    if(G.state==='lobby'&&G.op3){const p=G.op3.root.position;this.put(n++,p.x,.013,p.z,0,.36,.36,0,.95)}
    this.cm.geometry.instanceCount=n;this.cA.needsUpdate=this.cB.needsUpdate=this.cC.needsUpdate=true;
    // توزيع الأضواء المتحركة
    const c=G.cam.position;for(const s of new Set(W.pool.map(p=>p.src))){const P=W.pool.filter(p=>p.src===s),near=s.map(o=>[o,(o.p[0]-c.x)**2+(o.p[2]-c.z)**2]).sort((a,b)=>a[1]-b[1]).slice(0,P.length).map(o=>o[0]);
      for(const p of P){const keep=p.cur&&near.includes(p.cur);if(keep)p.k=Math.min(1,p.k+dt*1.5);else{p.k=Math.max(0,p.k-dt*2.2);if(p.k===0){const o=near.find(o=>!P.some(q=>q.cur===o));p.cur=o||null;if(o){p.l.position.set(o.p[0]+(o.n?o.n[0]*1.3:0),o.p[1]-(o.n?.5:0),o.p[2]+(o.n?o.n[1]*1.3:0));p.l.color.copy(o.c)}}}p.l.intensity=p.I*p.k*p.k*(3-2*p.k)}}
  },
  settle(){for(let i=0;i<40;i++)this.step(G.time,.1)},
  // رذاذ عند الخطوات على الأرض المبللة
  splash(p,big){if(!this.U.wet.value||p.y>.1||G.cam.position.distanceToSquared(p)>900)return;const W=G.map;if(W.roofT){const d=W.roofT.image,x=Math.floor((p.x+W.X)*4),z=Math.floor((p.z+W.Z)*4),q=(z*d.width+x)*4;if(d.data[q])return}
    FX.part(tmp2.set(p.x,p.y+.04,p.z),big?12:5,0x9fb8c4,big?1.8:1,big?1:.6);FX.puff(tmp2.set(p.x,p.y+.12,p.z),.12,big?1.1:.6,.32,0x8fa6b4,false,.35)},
  // ——— الانعكاس المستوي: كاميرا معكوسة بنصف الدقة ———
  reflect(){
    const U=this.U,r=G.r,R=Gfx.post&&Gfx.post.t.rf,c=G.cam;if(!R||!Perf.ref()||!U.wet.value||c.position.y<.05){U.rk.value=0;this.rfW=null;return}
    if(Perf.half()&&this.rfW===G.map&&this.rfR===R&&!(Gfx.fr&1)&&G.state==='play'&&c.position.distanceToSquared(this.rfP)<1)return;this.rfW=G.map;this.rfR=R;(this.rfP||(this.rfP=new THREE.Vector3())).copy(c.position);
    const v=this.vc||(this.vc=new THREE.PerspectiveCamera()),e=v.matrix.elements,m=c.matrixWorld.elements;c.updateMatrixWorld();v.matrixAutoUpdate=false;
    for(let k=0;k<4;k++){const s=k===0?-1:1;e[k*4]=m[k*4]*s;e[k*4+1]=-m[k*4+1]*s;e[k*4+2]=m[k*4+2]*s;e[k*4+3]=m[k*4+3]}
    v.matrixWorld.copy(v.matrix);v.matrixWorldNeedsUpdate=true;v.matrixWorldInverse.copy(v.matrixWorld).invert();v.near=c.near;v.far=c.far;v.fov=c.fov;v.aspect=c.aspect;
    const p=v.projectionMatrix.copy(c.projectionMatrix),a=p.elements;a[8]*=-1;v.projectionMatrixInverse.copy(p).invert();
    // قص كل ما تحت مستوى الأرض
    const pl=(this.pl||(this.pl=new THREE.Plane())).set(this.up||(this.up=new THREE.Vector3(0,1,0)),-.01);const q=this.pq||(this.pq=new THREE.Plane());q.copy(pl).applyMatrix4(v.matrixWorldInverse);const n=q.normal,w=q.constant,X=(Math.sign(n.x)+a[8])/a[0],Y=(Math.sign(n.y)+a[9])/a[5],Z=-1,K=(1+a[10])/a[14],D=2/(n.x*X+n.y*Y+n.z*Z+w*K);a[2]=n.x*D;a[6]=n.y*D;a[10]=n.z*D+1;a[14]=w*D;
    U.rm.value.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(p).multiply(v.matrixWorldInverse);
    U.rk.value=0;U.rf.value=this.bk;const cm=this.cm;if(cm)cm.visible=false;const W=G.map,dp=W.dome.position.y;W.dome.position.y=-c.position.y;r.setRenderTarget(R);r.clear();r.render(G.scene,v);W.dome.position.y=dp;if(cm)cm.visible=true;U.rf.value=R.texture;U.rk.value=1}
};
