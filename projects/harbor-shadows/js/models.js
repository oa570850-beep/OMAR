'use strict';
// بناء النماذج ثلاثية الأبعاد برمجيًا: مُجمِّع هندسي، خامات، جنود، أسلحة
const lin = h => new THREE.Color(h).convertSRGBToLinear();
const V3 = (x,y,z)=>new THREE.Vector3(x,y,z);
const Tex = {
  // الرسم بإحداثيات 256 على لوحة 512
  canvas(fn){const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');x.scale(2,2);fn(x,256);return c},
  make(fn,size=256){
    const c=document.createElement('canvas'); c.width=c.height=size; fn(c.getContext('2d'),size);
    const t=new THREE.CanvasTexture(c); t.wrapS=t.wrapT=THREE.RepeatWrapping; t.encoding=THREE.sRGBEncoding; t.anisotropy=Math.min(4,Perf.af()); return t;
  },
  grain(x,s,n,a){for(let i=0;i<n;i++){x.fillStyle=Math.random()<.5?`rgba(0,0,0,${a*Math.random()})`:`rgba(255,255,255,${a*Math.random()})`;const r=1+Math.random()*3;x.fillRect(Math.random()*s,Math.random()*s,r,r)}},
  blot(x,s,n,a){for(let i=0;i<n;i++){const X=Math.random()*s,Y=Math.random()*s,r=s*(.06+Math.random()*.2);for(const ox of[-s,0,s])for(const oy of[-s,0,s]){const g=x.createRadialGradient(X+ox,Y+oy,0,X+ox,Y+oy,r);g.addColorStop(0,`rgba(0,0,0,${a})`);g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(X+ox-r,Y+oy-r,r*2,r*2)}}}
};
const Mats = {
  tile:{concrete:4,asphalt:7,metal:2.4,crate:1.3,plaster:4,wood:2,sand:8,brick:2,rock:5,plain:1,grass:8,paint:3,steel:1.5},
  cache:null,
  get(k){
    if(!this.cache){
      const T=Tex, base=(x,s,c)=>{x.fillStyle=c;x.fillRect(0,0,s,s)};
      const defs={
        concrete:(x,s)=>{base(x,s,'#d6d2ca');T.blot(x,s,14,.07);T.grain(x,s,2600,.09);x.strokeStyle='rgba(0,0,0,.28)';x.lineWidth=2;x.strokeRect(0,0,s,s);x.strokeStyle='rgba(0,0,0,.18)';x.beginPath();x.moveTo(30,0);x.lineTo(52,60);x.lineTo(44,110);x.stroke()},
        asphalt:(x,s)=>{base(x,s,'#c9c5bf');T.blot(x,s,20,.1);T.grain(x,s,6000,.16)},
        metal:(x,s)=>{for(let i=0;i<8;i++){const g=x.createLinearGradient(i*32,0,i*32+32,0);g.addColorStop(0,'#8f8f8f');g.addColorStop(.25,'#f4f4f4');g.addColorStop(.6,'#e2e2e2');g.addColorStop(.8,'#a8a8a8');g.addColorStop(1,'#8f8f8f');x.fillStyle=g;x.fillRect(i*32,0,32,s)}T.blot(x,s,8,.12);T.grain(x,s,900,.03)},
        crate:(x,s)=>{base(x,s,'#d8b98a');for(let i=0;i<5;i++){x.fillStyle=`rgba(90,55,20,${.05+Math.random()*.16})`;x.fillRect(0,i*51,s,49);x.fillStyle='rgba(40,20,5,.6)';x.fillRect(0,i*51+49,s,3)}x.fillStyle='#c39f6c';x.fillRect(0,0,30,s);x.fillRect(s-30,0,30,s);x.strokeStyle='rgba(50,28,8,.7)';x.lineWidth=3;x.strokeRect(1,1,s-2,s-2);x.strokeRect(30,-5,s-60,s+10);x.fillStyle='#4a3a28';for(const a of[14,s-14])for(const b of[20,128,236])x.fillRect(a-3,b-3,6,6);T.grain(x,s,1500,.09)},
        plaster:(x,s)=>{base(x,s,'#ece4d6');T.blot(x,s,16,.06);T.grain(x,s,2200,.06);x.fillStyle='rgba(120,80,50,.22)';for(let i=0;i<4;i++)x.fillRect(150+i%2*12,170+i*9,22,7)},
        wood:(x,s)=>{base(x,s,'#cfb089');for(let i=0;i<8;i++){x.fillStyle=`rgba(60,35,12,${Math.random()*.25})`;x.fillRect(0,i*32,s,30);x.fillStyle='rgba(30,15,5,.55)';x.fillRect(0,i*32+30,s,2)}T.grain(x,s,1500,.1)},
        sand:(x,s)=>{base(x,s,'#e3d3b4');T.blot(x,s,24,.05);T.grain(x,s,5000,.09)},
        grass:(x,s)=>{base(x,s,'#cfd0b4');T.blot(x,s,40,.09);T.grain(x,s,7000,.17)},
        brick:(x,s)=>{base(x,s,'#b9ab98');for(let r=0;r<8;r++)for(let c=-1;c<5;c++){const v=200+Math.random()*45|0;x.fillStyle=`rgb(${v},${v-14},${v-34})`;x.fillRect(c*64+(r%2)*32+1,r*32+1,61,29)}T.grain(x,s,2200,.1)},
        // طلاء معدني متآكل: خدوش وسيلان صدأ
        paint:(x,s)=>{base(x,s,'#eeebe5');T.blot(x,s,14,.06);T.grain(x,s,900,.03);const R=Math.random;for(let i=0;i<34;i++){const X=R()*s,Y=R()*s,r=.8+R()*R()*5;for(const dx of[-s,0,s])for(const dy of[-s,0,s]){const g=x.createRadialGradient(X+dx,Y+dy,0,X+dx,Y+dy,r);g.addColorStop(0,'rgba(78,40,22,.75)');g.addColorStop(.55,'rgba(120,66,36,.5)');g.addColorStop(1,'rgba(120,66,36,0)');x.fillStyle=g;x.fillRect(X+dx-r,Y+dy-r,2*r,2*r)}if(i%3===0){const L=14+R()*40,g=x.createLinearGradient(0,Y,0,Y+L);g.addColorStop(0,'rgba(110,60,32,.4)');g.addColorStop(1,'rgba(110,60,32,0)');x.fillStyle=g;x.fillRect(X-1,Y,1.5+R()*2,L)}}x.lineWidth=.5;for(let i=0;i<46;i++){x.strokeStyle=R()<.5?'rgba(60,56,50,.3)':'rgba(255,255,255,.5)';const a=R()*s,b=R()*s;x.beginPath();x.moveTo(a,b);x.lineTo(a+R()*30-15,b+R()*6-3);x.stroke()}},
        steel:(x,s)=>{base(x,s,'#d8d6d2');T.blot(x,s,22,.14);T.grain(x,s,3000,.07);x.fillStyle='rgba(120,74,44,.14)';for(let i=0;i<30;i++)x.fillRect(Math.random()*s,Math.random()*s,Math.random()*22,Math.random()*9)},
        glass:null,room:null,plain:null,leaf:null,rubber:null,
        rock:(x,s)=>{base(x,s,'#d9d4cb');T.blot(x,s,30,.12);T.grain(x,s,5200,.14);x.strokeStyle='rgba(40,32,26,.3)';for(let i=0;i<16;i++){let a=Math.random()*s,b=Math.random()*s;x.lineWidth=.6+Math.random()*1.4;x.beginPath();x.moveTo(a,b);for(let k=0;k<5;k++){a+=Math.random()*34-17;b+=8+Math.random()*12;x.lineTo(a,b)}x.stroke()}}};
      this.cache={}; for(const n in defs) this.cache[n]=Gfx.material(n,n==='sand'?Gfx.ground([176,166,150],[238,230,214],26):n==='grass'?Gfx.ground([140,146,112],[226,216,178],44,1.3):n==='crate'&&Gfx.img.wood_c?Sol.crate():defs[n]&&T.canvas(defs[n]));
      this.cache.signs=Mach.signs();this.cache.neon=new THREE.MeshBasicMaterial({vertexColors:true,map:Neon.sheet()});
      this.cache.glow=new THREE.MeshBasicMaterial({vertexColors:true});
      const gc=T.canvas((x,s)=>{x.fillStyle='#e8e8e8';x.fillRect(0,0,s,s);T.grain(x,s,9000,.10);x.strokeStyle='rgba(255,255,255,.35)';x.lineWidth=.5;for(let i=0;i<26;i++){const a=Math.random()*s,b=Math.random()*s;x.beginPath();x.moveTo(a,b);x.lineTo(a+Math.random()*26-13,b+Math.random()*8-4);x.stroke()}});
      this.cache.gun=new THREE.MeshPhysicalMaterial({clearcoat:.45,clearcoatRoughness:.12,vertexColors:true,map:Gfx.tex(gc,true),normalMap:Gfx.normalFrom(gc,.9),roughness:.42,metalness:.4,envMapIntensity:.85});Neon.patch(this.cache.gun,3,130);
    }
    return this.cache[k];
  }
};
class Mesher{
  constructor(){this.b={}}
  buf(m){if(this.fine&&m!=='glow'&&m!=='signs'&&m!=='neon')m+='~';return this.b[m]||(this.b[m]={p:[],n:[],u:[],c:[]})}
  // صندوق بإحداثيات عالمية مع تظليل خفيف عند القاعدة
  box(x0,y0,z0,x1,y1,z1,mat,hex,ao=1){
    const b=this.buf(mat), c=lin(hex), k=1/(Mats.tile[mat]||1);
    const F=(v,n,uv)=>{for(const i of[0,1,2,0,2,3]){const q=v[i];b.p.push(q[0],q[1],q[2]);b.n.push(n[0],n[1],n[2]);const w=uv(q);b.u.push(w[0]*k,w[1]*k);
      const s=ao&&q[1]===y0&&n[1]===0?.62:1;b.c.push(c.r*s,c.g*s,c.b*s)}};
    F([[x1,y0,z1],[x1,y0,z0],[x1,y1,z0],[x1,y1,z1]],[1,0,0],q=>[z1-q[2],q[1]-y0]);
    F([[x0,y0,z0],[x0,y0,z1],[x0,y1,z1],[x0,y1,z0]],[-1,0,0],q=>[q[2]-z0,q[1]-y0]);
    F([[x0,y1,z1],[x1,y1,z1],[x1,y1,z0],[x0,y1,z0]],[0,1,0],q=>[q[0]-x0,z1-q[2]]);
    F([[x0,y0,z0],[x1,y0,z0],[x1,y0,z1],[x0,y0,z1]],[0,-1,0],q=>[q[0]-x0,q[2]-z0]);
    F([[x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1]],[0,0,1],q=>[q[0]-x0,q[1]-y0]);
    F([[x1,y0,z0],[x0,y0,z0],[x0,y1,z0],[x1,y1,z0]],[0,0,-1],q=>[x1-q[0],q[1]-y0]);
    return this;
  }
  geo(g,m,mat,hex){
    const b=this.buf(mat), c=lin(hex); g=g.index?g.toNonIndexed():g; if(m) g.applyMatrix4(m);
    const P=g.attributes.position.array,N=g.attributes.normal.array,U=g.attributes.uv?g.attributes.uv.array:null;
    for(let i=0;i<P.length/3;i++){b.p.push(P[i*3],P[i*3+1],P[i*3+2]);b.n.push(N[i*3],N[i*3+1],N[i*3+2]);b.u.push(U?U[i*2]:0,U?U[i*2+1]:0);b.c.push(c.r,c.g,c.b)}
    return this;
  }
  // صندوق محلي بمركز ودوران حول X
  // صندوق مشطوف الحواف: الحواف تلتقط الضوء كما في المعدن المشغول
  chamfer(w,h,d,b){
    const X=w/2,Y=h/2,Z=d/2,p=[],n=[],u=[],pt=(a,q)=>[q[0]*(X-(a===0?0:b)),q[1]*(Y-(a===1?0:b)),q[2]*(Z-(a===2?0:b))],k=7;
    const face=v=>{const a=V3(...v[1]).sub(V3(...v[0])).cross(V3(...v[2]).sub(V3(...v[0]))).normalize(),c=v.reduce((s,q)=>s.add(V3(...q)),V3(0,0,0));if(a.dot(c)<0){v.reverse();a.negate()}const t=[Math.abs(a.x),Math.abs(a.y),Math.abs(a.z)],m=t.indexOf(Math.max(...t));for(let i=1;i<v.length-1;i++)for(const q of[v[0],v[i],v[i+1]]){p.push(...q);n.push(a.x,a.y,a.z);u.push(q[m===0?2:0]*k,q[m===1?2:1]*k)}};
    const S2=[-1,1];for(let a=0;a<3;a++)for(const s of S2)face([[-1,-1],[1,-1],[1,1],[-1,1]].map(([i,j])=>{const q=[0,0,0];q[a]=s;q[(a+1)%3]=i;q[(a+2)%3]=j;return pt(a,q)}));
    for(let a=0;a<3;a++)for(const i of S2)for(const j of S2){const e=(t,f)=>{const q=[0,0,0];q[a]=t;q[(a+1)%3]=i;q[(a+2)%3]=j;return pt(f,q)};face([e(-1,(a+1)%3),e(1,(a+1)%3),e(1,(a+2)%3),e(-1,(a+2)%3)])}
    for(const x of S2)for(const y of S2)for(const z of S2)face([pt(0,[x,y,z]),pt(1,[x,y,z]),pt(2,[x,y,z])]);
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(n,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(u,2));return g;
  }
  // دمج نموذج محلي داخل العالم
  append(o,M){const N=new THREE.Matrix3().getNormalMatrix(M),v=V3(0,0,0);for(const k in o.b){const s=o.b[k],d=this.buf(k);for(let i=0;i<s.p.length;i+=3){v.set(s.p[i],s.p[i+1],s.p[i+2]).applyMatrix4(M);d.p.push(v.x,v.y,v.z);v.set(s.n[i],s.n[i+1],s.n[i+2]).applyMatrix3(N).normalize();d.n.push(v.x,v.y,v.z);d.c.push(s.c[i],s.c[i+1],s.c[i+2])}for(const u of s.u)d.u.push(u)}return this}
  cb(x,y,z,w,h,d,hex,mat='plain',rx=0,rz=0){
    const g=mat==='glow'?new THREE.BoxGeometry(w,h,d):this.chamfer(w,h,d,Math.min(w,h,d,.4)*.2);
    if(mat==='paint'||mat==='steel'){const u=g.attributes.uv,o=(Math.abs(x*7.3+y*3.1+z*5.7))%1;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*.06+o,u.getY(i)*.06+o)}
    return this.geo(g,new THREE.Matrix4().compose(V3(x,y,z),new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,0,rz)),V3(1,1,1)),mat,hex);
  }
  limb(a,b,r1,r2,hex,mat='plain',seg=14){
    const A=V3(...a),B=V3(...b),d=B.clone().sub(A),L=d.length();
    const q=new THREE.Quaternion().setFromUnitVectors(V3(0,1,0),d.normalize());
    return this.geo(new THREE.CylinderGeometry(r2,r1,L,seg,1,Math.max(r1,r2)<.045&&L>.25),new THREE.Matrix4().compose(A.add(B).multiplyScalar(.5),q,V3(1,1,1)),mat,hex);
  }
  ball(x,y,z,rx,ry,rz,hex,mat='plain',seg=12){
    return this.geo(new THREE.SphereGeometry(1,seg,Math.max(6,seg*.7|0)),new THREE.Matrix4().compose(V3(x,y,z),new THREE.Quaternion(),V3(rx,ry,rz)),mat,hex);
  }
  build(shadow){
    const g=new THREE.Group();
    for(const m in this.b){const b=this.b[m],q=new THREE.BufferGeometry();
      q.setAttribute('position',new THREE.Float32BufferAttribute(b.p,3));q.setAttribute('normal',new THREE.Float32BufferAttribute(b.n,3));
      q.setAttribute('uv',new THREE.Float32BufferAttribute(b.u,2));q.setAttribute('color',new THREE.Float32BufferAttribute(b.c,3));
      const h=new THREE.Mesh(q,Mats.get(m.replace('~',''))); if(shadow){if(m.endsWith('~'))h.layers.set(1);h.castShadow=!/glow|signs|neon|room|~/.test(m);if(m==='signs')h.renderOrder=3;h.receiveShadow=true} g.add(h)}
    return g;
  }
}
// ——— الأسلحة: الفوهة نحو ‎-Z والأصل عند المقبض ———
const GunCache={};
function buildGun(id,att={},camo=0x3b4448,split=false){
  const key=[id,att.sight,att.muzzle,att.mag,att.grip,camo,split].join(); 
  if(!GunCache[key]){
    const m=new Mesher(), Q=split?new Mesher():m, D=0x1d2224, D2=0x2b3235, M=0x596367, g='gun', C=camo;
    const P={ // طول الجسم، طول الواقي، طول السبطانة ونصف قطرها، الأخمص
      saqr:[.26,.24,.17,.011,.24],wamid:[.22,.1,.09,.011,.17],sayl:[.32,.2,.26,.014,.25],nab:[.28,.3,.2,.011,.26],
      mada:[.32,.26,.42,.015,.29],raad:[.24,.26,.22,.015,.25],shazya:[.17,0,.02,.01,0],isar:[.2,0,.05,.01,0],mitraqa:[.17,0,.1,.013,0],zair:[.28,.22,.2,.013,.25],hubub:[.3,.2,.14,.011,.2],nahl:[.24,.06,.05,.012,.13],qaws:[.24,.2,.03,.008,.24]}[id];
    const [bl,hl,br,r,st]=P, f=-bl*.62; let top=.095;
    const pis=SECONDARY.includes(id);
    if(id==='mitraqa'){ // مسدس دوّار
      m.cb(0,.055,-.1,.022,.03,.14,C,g).limb([0,.06,-.14],[0,.06,-.255],.0125,.0125,M,g).cb(0,.038,-.18,.016,.018,.13,D,g).limb([0,.045,-.095],[0,.045,-.03],.027,.027,M,g,6).cb(0,.05,-.01,.022,.05,.05,C,g).cb(0,.082,.012,.008,.022,.014,D,g,-.4).cb(0,-.012,.018,.027,.13,.045,0x6b4a33,g,.3).cb(0,-.002,-.045,.006,.006,.05,D,g).cb(0,.012,-.068,.006,.03,.006,D,g).cb(0,.076,-.1,.012,.01,.26,D,g); top=.08;
    }else if(pis){
      m.cb(0,.055,-.045,.03,.034,.19,C,g).cb(0,.03,-.045,.026,.02,.175,D,g).cb(0,-.03,.03,.027,.1,.045,D2,g,.22).limb([0,.055,-.13],[0,.055,id==='isar'?-.2:-.155],r,r,M,g); if(id==='isar') m.cb(0,-.11,.05,.022,.1,.034,D,g,.22).cb(0,.028,-.1,.03,.03,.09,D2,g);
      Q.cb(0,-.045,.033,.02,.1,.032,D,g,.22).cb(0,-.09,.043,.029,.012,.047,D,g,.22);
      for(let i=0;i<4;i++) m.cb(0,.055,.02+i*.008,.032,.028,.003,D,g); m.cb(0,.0,-.045,.006,.006,.05,D,g).cb(0,.015,-.07,.006,.03,.006,D,g); top=.074;
    }else{
      m.cb(0,.05,f+bl/2,.046,.066,bl,C,g).cb(0,.025,f+bl/2,.04,.03,bl*.9,D2,g);
      m.cb(0,.09,f+bl/2-hl*.35,.022,.012,bl+hl*.7,D,g); for(let i=0;i<14;i++) m.cb(0,.098,f+bl-.02-i*(bl+hl*.6)/14,.022,.005,.008,D2,g);
      m.cb(.0245,.055,f+bl*.42,.003,.022,.06,D,g).cb(.03,.07,f+bl*.62,.014,.01,.02,M,g);
      if(hl){ m.cb(0,.052,f-hl/2,.04,.05,hl,id==='sayl'||id==='raad'?D2:C,g); for(let i=0;i<4;i++) m.cb(0,.052,f-hl*(i+.6)/4.4,.043,.014,hl*.13,D,g)}
      m.limb([0,.056,f-hl],[0,.056,f-hl-br],r,r,M,g).limb([0,.056,f-hl-br+.05],[0,.056,f-hl-br],r*1.6,r*1.6,D,g);
      for(const x of[-1,1]){m.limb([x*.02,.042,f+bl*.2],[x*.0255,.042,f+bl*.2],.0045,.0045,M,g,10).limb([x*.02,.042,f+bl*.82],[x*.0255,.042,f+bl*.82],.0045,.0045,M,g,10).limb([x*.02,.03,.01],[x*.026,.03,.01],.007,.007,D,g,12).cb(x*.026,.034,.018,.004,.005,.02,M,g,.5);if(hl>.15)for(let i=0;i<5;i++)m.cb(x*.0205,.066,f-hl*(i+.5)/5.4,.004,.008,hl*.1,0x0c0e0f,g).cb(x*.021,.04,f-hl*(i+.5)/5.4,.003,.012,hl*.12,D2,g)}
      m.cb(-.0245,.055,f+bl*.4,.003,.018,.05,D2,g).cb(0,.012,f+.05,.036,.03,.075,D,g).cb(.0245,.068,f+bl*.42,.004,.004,.07,M,g).limb([0,.032,f-hl*.1],[0,.032,f-hl*.95],.006,.006,D,g,8);
      m.cb(0,-.035,.035,.032,.11,.045,D2,g,.3).cb(0,-.005,-.03,.008,.006,.07,D,g).cb(0,.012,-.02,.006,.024,.006,M,g);
      const s0=f+bl; m.limb([0,.055,s0],[0,.05,s0+st*.7],.013,.013,D,g).cb(0,.032,s0+st*.72,.034,.085,st*.45,C,g).cb(0,.022,s0+st*.97,.036,.115,.022,D,g);
      const e=att.mag==='ext'?1.4:1, mz=f+.05;
      if(id==='sayl') Q.cb(0,-.05,mz+.02,.085,.11*e,.12,D2,g).cb(.0,.04,mz,.06,.02,.05,0xb8893a,g);
      else if(id==='raad') m.limb([0,.022,f],[0,.022,f-hl-br*.7*e],.014,.014,D,g).cb(0,.02,f-hl*.55,.05,.04,.13,D2,g);
      else if(id==='mada'){Q.cb(0,-.01,mz+.03,.034,.06*e,.08,D,g);m.limb([.02,.05,.03],[.075,.03,.045],.006,.006,M,g).ball(.08,.028,.046,.012,.012,.012,D,g)}
      else if(id==='qaws'){ // ذراعا القوس والوتر والسهم
        for(const x of[-1,1]) m.limb([0,.05,f-hl+.02],[x*.13,.05,f-hl-.01],.013,.01,C,g).limb([x*.13,.05,f-hl-.01],[x*.21,.05,f-hl+.07],.01,.006,C,g).limb([x*.21,.05,f-hl+.07],[0,.082,f+.03],.0018,.0018,0xf0e6d2,g,5).ball(x*.21,.05,f-hl+.07,.013,.02,.013,D,g);
        m.limb([0,.087,f+.03],[0,.087,f-hl-.05],.004,.004,0xb8733a,g,6).limb([0,.087,f-hl-.05],[0,.087,f-hl-.085],.008,.001,M,g,6); for(const x of[-1,1]) m.cb(x*.008,.09,f+.03,.012,.002,.04,0xff6a45,g); top=.1; }
      else if(id==='nahl') Q.cb(0,.118,mz-.06,.03,.028,.2*e,D2,g).cb(0,.118,mz-.06,.032,.012,.16*e,0xb8893a,g);
      else if(id==='hubub') Q.cb(0,-.045*e,.11,.028,.12*e,.06,D,g,-.12);
      else if(id==='zair'){ Q.cb(0,-.03,mz+.02,.028,.08,.06,D,g,-.2).cb(0,-.09*e,mz-.012,.028,.09*e,.058,D,g,-.5);m.cb(0,.095,f-hl*.5,.014,.014,hl*.8,M,g).cb(0,.03,f-hl*.5,.044,.03,hl*.9,0x7a5234,g); }
      else Q.cb(0,-.05*e,mz+.02,.026,.14*e,.055,D,g,id==='wamid'?0:-.2).cb(0,-.05-.055*e,mz+.02-(id==='wamid'?0:.018),.03,.014,.06,att.mag==='fast'?0xc4472b:D2,g,id==='wamid'?0:-.2);
      if(att.grip==='firm') m.cb(0,-.02,f-hl*.6,.026,.1,.032,D,g); if(att.grip==='lite') m.cb(0,-.005,f-hl*.55,.024,.045,.1,D,g,.5);
      if(id==='mada'||id==='sayl') for(const x of[-1,1]) m.limb([x*.015,.03,f-hl*.9],[x*.05,.0,f-hl*.9+.16],.005,.004,D,g);
    }
    if(id==='nahl') top=.128; const mz=id==='shazya'?-.155:id==='isar'?-.2:id==='mitraqa'?-.255:f-hl-br; let end=mz;
    if(att.muzzle==='sil'){m.limb([0,.056,mz+.01],[0,.056,mz-.15],.019,.019,D,g,14);end-=.15}
    if(att.muzzle==='comp'){m.cb(0,.056,mz-.02,.034,.03,.05,M,g);end-=.045}
    let sy, sz=pis?-.02:id==='nahl'?f+bl*.8:f+bl*.55; const sight=id==='mada'?'scope':att.sight||'none';
    if(sight==='none'){ sy=top+.034;
      for(const x of[-1,1]) m.cb(x*.0085,top+.024,pis?.035:f+bl-.03,.005,.022,.007,D,g);
      m.cb(0,top+.012,pis?.035:f+bl-.03,.022,.012,.01,D,g).cb(0,top+.015,pis?mz+.025:f-hl+.03,.0036,.036,.005,D,g).cb(0,top+.034,pis?mz+.025:f-hl+.03,.0036,.005,.005,0xff6a3c,'glow');
    }else if(sight==='dot'){ sy=top+.04;
      m.cb(0,top+.008,sz,.03,.014,.05,D,g); for(const x of[-1,1]) m.cb(x*.022,sy,sz,.004,.05,.03,D,g); m.cb(0,sy+.025,sz,.048,.004,.03,D,g).ball(0,sy,sz-.01,.0017,.0017,.0017,0xff2a1a,'glow',8);
    }else{ sy=top+.045; const L=sight==='scope'?.13:.075;
      m.limb([0,sy,sz+L],[0,sy,sz-L],.017,.017,D,g,16).limb([0,sy,sz-L*.7],[0,sy,sz-L*1.35],.019,.027,D,g,16).limb([0,sy,sz+L*.8],[0,sy,sz+L*1.25],.018,.022,D,g,16);
      for(const z of[-.4,.4]) m.cb(0,sy-.024,sz+z*L,.022,.03,.018,D2,g); m.limb([0,sy,sz],[0,sy+.032,sz],.01,.01,D2,g).ball(0,sy,sz-L*1.33,.024,.024,.003,0x5fb7c4,'glow');
    }
    GunCache[key]={g:m.build(),muzzle:end,sightY:sy,hand:pis?null:f-hl*.55,mag:split&&!['raad','qaws','mitraqa'].includes(id)?Q.build():null,magZ:pis?.03:f+.07};
  }
  const c=GunCache[key],o=c.g.clone(),M=c.mag&&c.mag.clone();if(M)o.add(M);return {obj:o,muzzle:c.muzzle,sightY:c.sightY,hand:c.hand,mag:M,magZ:c.magZ};
}
// سلاح بيد اللاعب من منظور الشخص الأول
function buildView(id,att,camo,op){
  if(Sol.gltf){ // ذراعان حقيقيتان مستخرجتان من الجندي
    const gun=buildGun(id,att,camo,true),g=new THREE.Group(),p=gun.hand===null,L=Sol.arm(p?'pistolLeft':'rifleLeft',op),R=Sol.arm(p?'pistolRight':'rifleRight',op);if(!p)L.position.set(0,.004,gun.hand+.138);g.add(gun.obj,L,R);return Object.assign(gun,{obj:g,left:L});
  }
  const gun=buildGun(id,att,camo), a=new Mesher(), sl=op.cloth, gl=op.vest, h=gun.hand;
  const hand=(x,y,z,s)=>{a.ball(x,y,z,.034,.042,.044,gl,'plain',12);for(let i=0;i<4;i++)a.limb([x+s*.03,y+.022-i*.017,z-.022],[x-s*.012,y+.026-i*.017,z-.042],.0095,.008,gl)};
  hand(.004,-.035,.035,1); a.limb([.02,-.05,.07],[.17,-.27,.6],.036,.062,sl).limb([.018,-.045,.06],[.03,-.068,.105],.04,.041,op.gear);
  if(h===null){hand(-.012,-.045,.02,-1);a.limb([-.025,-.06,.05],[-.17,-.2,.38],.036,.055,sl)}
  else{hand(-.004,.012,h,-1);a.limb([-.02,-.005,h+.02],[-.27,-.27,h+.62],.034,.062,sl).limb([-.02,-.004,h+.02],[-.044,-.03,h+.07],.039,.041,op.gear)}
  const g=new THREE.Group(); g.add(gun.obj,a.build()); return Object.assign(gun,{obj:g});
}
// ——— الجنود ———
const BodyCache={};
function bodyParts(o){
  const k=[o.cloth,o.vest,o.gear,o.scarf,o.bot,o.heavy].join(); if(BodyCache[k]) return BodyCache[k];
  const S1=0xb98563,B=0x1b1a18; if(o.bot)return BodyCache[k]=Mach.bot(o); const C=o.cloth,V=o.vest,G1=o.gear, R={};
  {
    const m=new Mesher();
    m.ball(0,.03,0,.185,.16,.135,C).limb([0,-.02,0],[0,.24,0],.165,.175,C,'plain',14).ball(0,.27,0,.195,.29,.135,C).ball(0,.3,-.01,.185,.21,.155,V).cb(0,.24,-.13,.27,.26,.06,V).cb(0,.28,.13,.27,.32,.07,V);
    for(const x of[-.09,0,.09]) m.cb(x,.16,-.175,.075,.13,.045,G1).cb(x,.215,-.18,.078,.03,.05,V);
    m.cb(0,.3,.21,.24,.3,.11,G1).cb(0,.34,.27,.18,.12,.04,V).limb([.09,.42,.2],[.1,.74,.22],.006,.004,B).cb(0,.0,0,.33,.05,.25,B).cb(.17,-.05,.0,.05,.14,.1,G1);
    for(const s of[-1,1]) m.cb(s*.11,.46,0,.06,.05,.24,V).ball(s*.2,.405,0,.078,.085,.082,C);
    m.ball(0,.5,-.01,.115,.075,.12,o.scarf).cb(.05,.4,-.155,.1,.16,.02,o.scarf,'plain',-.15,.2);
    // اليدان على السلاح
    m.limb([.22,.4,0],[.27,.16,-.1],.062,.05,C).limb([.27,.16,-.1],[.12,.25,-.3],.05,.038,C).ball(.1,.26,-.33,.045,.05,.05,V);
    m.limb([-.22,.4,0],[-.22,.2,-.22],.062,.05,C).limb([-.22,.2,-.22],[.03,.3,-.52],.05,.036,C).ball(.055,.3,-.55,.045,.045,.055,V);
    m.cb(-.235,.34,-.04,.1,.05,.11,o.scarf);
    R.torso=m.build(); const h=new Mesher();
    h.ball(0,.1,0,.098,.125,.112,S1,'plain',14).ball(0,.05,-.018,.1,.075,.112,o.scarf,'plain',14).ball(0,.155,.008,.128,.115,.142,V,'plain',16).cb(0,.135,-.125,.2,.025,.05,V).cb(0,.095,-.1,.165,.055,.05,B).cb(0,.097,-.127,.14,.036,.006,0x4f9aa0,'glow');
    for(const s of[-1,1]) h.ball(s*.118,.08,.01,.03,.05,.045,B); h.cb(0,.22,-.095,.05,.04,.03,B); R.head=h.build();
    const t=new Mesher(); t.limb([0,.02,0],[0,-.42,0],.092,.066,C).cb(0,-.22,0,.15,.12,.15,C); t.ball(0,-.42,-.02,.07,.08,.07,G1); R.thigh=t.build();
    const n=new Mesher(); n.limb([0,0,0],[0,-.34,0],.066,.052,C).limb([0,-.24,0],[0,-.41,0],.062,.055,B).ball(0,-.42,-.045,.058,.045,.13,B); R.shin=n.build();
  }
  return BodyCache[k]=R;
}
function buildSoldier(o,gunId,att,camo){
  if(Sol.gltf&&!o.bot) return Sol.build(o,gunId,att||{},camo);
  if(o.bot) return Mach.build(o);
  const p=bodyParts(o), root=new THREE.Group(), hips=new THREE.Group(), torso=new THREE.Group(), head=new THREE.Group(), legs=[];
  hips.position.y=.9; root.add(hips); torso.position.y=.04; torso.add(p.torso.clone()); hips.add(torso); head.position.y=.56; head.add(p.head.clone()); torso.add(head);
  for(const s of[-1,1]){const t=new THREE.Group(),k=new THREE.Group();t.position.set(s*.1,-.02,0);t.add(p.thigh.clone());k.position.y=-.42;k.add(p.shin.clone());t.add(k);hips.add(t);legs.push([t,k])}
  let muzzle=null;
  if(!o.bot){const g=buildGun(gunId,att,camo);g.obj.position.set(.09,.3,-.34);torso.add(g.obj);muzzle=g}
  const arms=[];
  return {root,hips,torso,head,legs,arms,muzzle,ph:rnd(6)};
}
function poseSoldier(m,spd,pitch,crouch,dt,air,o){
  if(m.real) return Sol.pose(m,spd,pitch,crouch,dt,o);
  if(m.kind===4) return Mach.poseWalker(m,spd,dt);
  m.ph+=dt*(2.2+spd*1.75)*(spd>.2?1:0); const a=Math.min(1,spd/4)*.75, c=m.cr=lerp(m.cr||0,crouch?1:0,Math.min(1,dt*9)), t=performance.now()/1000;
  m.legs.forEach(([th,k],i)=>{const s=Math.sin(m.ph+i*Math.PI), s2=Math.cos(m.ph+i*Math.PI);
    th.rotation.x=air?.5-i*.4:lerp(s*a+(spd<.2?(i?-.1:.12):0),1.35-i*.9+s*a*.4,c); k.rotation.x=air?-.7:lerp(-Math.max(0,s2)*a*1.35-(spd<.2?.06:.1),-1.6+i*.25,c)});
  m.hips.position.y=lerp(.9+Math.abs(Math.sin(m.ph))*.035*a-.01,.52,c); m.torso.rotation.x=pitch-lerp(a*.16,.1,c); m.torso.rotation.y=Math.sin(m.ph)*.05*a;
  m.torso.position.y=.04+(spd<.2?Math.sin(t*1.7+m.ph)*.006:0); m.head.rotation.x=-pitch*.35;
  // ذراعا الآلة: تأرجح مع المشي وانقضاض عند الضربة
  if(m.arms.length){const K=m.kind;if(K===2){m.torso.rotation.x-=.38;m.head.rotation.x+=.34;m.hips.position.y-=.05}const L=m.lg=lerp(m.lg||0,o&&o.lunge>0?1:0,Math.min(1,dt*16));m.arms.forEach(([u,f],i)=>{const s=Math.sin(m.ph+i*Math.PI+Math.PI);u.rotation.x=lerp(.12+s*a*.7,i?1.0:.7,L);if(K===3&&i){u.rotation.x=.55;f.rotation.x=-.5-m.torso.rotation.x;u.rotation.z=.1;return}if(K===2&&spd>1)u.rotation.x=lerp(-.7+s*.35,1.1,L);u.rotation.z=(i?1:-1)*lerp(.12,-.18,L);f.rotation.x=lerp(.1+Math.max(0,s)*a*.5+Math.sin(t*2.1+m.ph+i)*.05,i?.3:.15,L)});m.head.rotation.y=spd<.3?Math.sin(t*.9+m.ph)*.35:0}
}
