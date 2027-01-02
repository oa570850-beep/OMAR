'use strict';
// القطار والرافعات وآلات الحصار: نماذج مفصّلة في إحداثيات محلية، تُدمج في العالم أو تُربط بالمفاصل
const Mach={
  INK:0x23282a,STEEL:0x6f7476,DARK:0x15181a,
  // لوحة لافتات واحدة: أرقام وعلامات تحذير [س، ص، عرض، ارتفاع] على 1024×512
  RECT:{loco:[0,0,512,128],box:[512,0,512,128],tank:[0,128,512,128],crane:[512,128,512,128],haz:[0,256,1024,64],flame:[0,320,192,192],load:[192,320,512,96],ship:[192,448,576,64]},
  signs(){
    const c=document.createElement('canvas');c.width=1024;c.height=512;const x=c.getContext('2d'),T=(k,t,f,col)=>{const r=this.RECT[k];x.font=f;x.fillStyle=col;x.textAlign='center';x.textBaseline='middle';x.fillText(t,r[0]+r[2]/2,r[1]+r[3]/2+4,r[2]-20)};
    T('loco','417','700 118px Changa, sans-serif','#f3e4c6');T('box','م ظ 2048','700 84px Changa, sans-serif','#f3e4c6');T('tank','سائل قابل للاشتعال','700 56px Changa, sans-serif','#8e2a1c');T('crane','رافعة 07','700 92px Changa, sans-serif','#f3e4c6');T('ship','سفينة الفنار','700 50px Changa, sans-serif','#f3e4c6');T('load','الحمولة القصوى 40 طن','600 40px Changa, sans-serif','#f3e4c6');
    x.save();x.beginPath();x.rect(0,256,1024,64);x.clip();x.fillStyle='#d9a21e';x.fillRect(0,256,1024,64);x.fillStyle='#17191a';for(let i=-1;i<18;i++){x.beginPath();x.moveTo(i*64,320);x.lineTo(i*64+32,320);x.lineTo(i*64+96,256);x.lineTo(i*64+64,256);x.fill()}x.restore();
    x.save();x.translate(96,416);x.rotate(Math.PI/4);x.fillStyle='#f1ece0';x.fillRect(-64,-64,128,128);x.fillStyle='#b3301f';x.fillRect(-58,-58,116,116);x.restore();x.fillStyle='#f6f0e2';x.beginPath();x.moveTo(96,366);x.quadraticCurveTo(132,410,118,440);x.quadraticCurveTo(96,466,74,440);x.quadraticCurveTo(62,414,84,404);x.quadraticCurveTo(96,390,96,366);x.fill();
    // تآكل الطلاء
    x.globalCompositeOperation='destination-out';for(let i=0;i<900;i++){x.globalAlpha=Math.random()*.7;const s=Math.random()*5+.5;x.fillRect(Math.random()*1024,Math.random()*512,s,s*.6)}
    const t=Gfx.tex(c,true);t.wrapS=t.wrapT=THREE.ClampToEdgeWrapping;return new THREE.MeshStandardMaterial({map:t,transparent:true,depthWrite:false,vertexColors:true,roughness:.7,metalness:.1,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});
  },
  sign(m,k,p,w,h,ry=0,rx=0){const r=this.RECT[k],g=new THREE.PlaneGeometry(w,h),u=g.attributes.uv;for(let i=0;i<4;i++)u.setXY(i,(r[0]+u.getX(i)*r[2])/1024,1-(r[1]+(1-u.getY(i))*r[3])/512);m.geo(g,new THREE.Matrix4().compose(V3(...p),new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,ry,0,'YXZ')),V3(1,1,1)),'signs',0xffffff)},
  bar(m,a,b,w,h,hex,mat='paint'){const A=V3(...a),B=V3(...b),d=B.clone().sub(A),L=d.length(),M=new THREE.Matrix4().lookAt(B,A,Math.abs(d.y)>L*.99?V3(1,0,0):V3(0,1,0)),g=new THREE.BoxGeometry(w,h,L),u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*.12,u.getY(i)*L*.3);M.setPosition(A.add(B).multiplyScalar(.5));m.geo(g,M,mat,hex)},
  // عارضة شبكية بأربعة أوتار وأقطار، على محور Z
  truss(m,x,y,z0,z1,w,h,n,hex,t=.16){const c=[[-w/2,0],[w/2,0],[w/2,h],[-w/2,h]].map(q=>[x+q[0],y+q[1]]),s=(z1-z0)/n;for(const q of c)this.bar(m,[q[0],q[1],z0],[q[0],q[1],z1],t,t,hex);
    for(let i=0;i<=n;i++){const z=z0+i*s;for(let k=0;k<4;k++){const a=c[k],b=c[(k+1)%4];this.bar(m,[a[0],a[1],z],[b[0],b[1],z],t*.6,t*.6,hex);if(i<n){const p=(i+k)%2;this.bar(m,[...(p?a:b),z],[...(p?b:a),z+s],t*.5,t*.5,hex)}}}},
  fine(m,f){const o=m.fine;m.fine=true;f();m.fine=o},
  rail(m,...a){this.fine(m,()=>this.rail0(m,...a))},
  ladder(m,...a){this.fine(m,()=>this.ladder0(m,...a))},
  bogie(m,...a){this.fine(m,()=>this.lite?this.bogieLite(m,...a):this.bogie0(m,...a))},
  coupler(m,...a){this.fine(m,()=>this.coupler0(m,...a))},
  // عجلات مبسّطة للقطار البعيد
  bogieLite(m,x){for(const a of[-.62,.62]){for(const s of[-1,1])m.limb([x+a,.46,s*.72],[x+a,.46,s*.86],.38,.38,this.STEEL,'steel',12);m.box(x+a-.1,.36,-.8,x+a+.1,.56,.8,'paint',this.INK,0)}for(const s of[-1,1])m.box(x-.9,.4,s*1.02-.08,x+.9,.66,s*1.02+.08,'paint',this.INK,0)},
  rail0(m,pts,h,hex,step=1.1){for(let i=0;i<pts.length-1;i++){const a=pts[i],b=pts[i+1],n=Math.max(1,Math.round(Math.hypot(b[0]-a[0],b[1]-a[1],b[2]-a[2])/step));for(const k of[.55,1])m.limb([a[0],a[1]+h*k,a[2]],[b[0],b[1]+h*k,b[2]],.02,.02,hex,'plain',5);for(let j=0;j<=n;j++){const q=[0,1,2].map(e=>lerp(a[e],b[e],j/n));m.limb(q,[q[0],q[1]+h,q[2]],.018,.018,hex,'plain',4)}}},
  ladder0(m,x,z,y0,y1,nx,nz,hex){const w=.2;for(const s of[-1,1])m.limb([x-nz*s*w,y0,z+nx*s*w],[x-nz*s*w,y1,z+nx*s*w],.018,.018,hex,'plain',6);for(let y=y0+.2;y<y1;y+=.3)m.limb([x-nz*w,y,z+nx*w],[x+nz*w,y,z-nx*w],.014,.014,hex,'plain',4)},
  // ——— عربات القطار ———
  bogie0(m,x){const S=this.STEEL,D=this.INK;for(const s of[-1,1]){
      for(const a of[-.62,.62]){const c=[x+a,.46],z=s*.78;m.limb([c[0],c[1],z-s*.06],[c[0],c[1],z+s*.06],.36,.36,S,'steel',18).limb([c[0],c[1],z-s*.1],[c[0],c[1],z-s*.06],.4,.4,S,'steel',18).limb([c[0],c[1],z+s*.06],[c[0],c[1],z+s*.066],.29,.29,D,'steel',14).limb([c[0],c[1],z+s*.05],[c[0],c[1],z+s*.13],.11,.09,S,'steel',12);m.cb(c[0],.46,s*1.02,.24,.24,.18,D,'paint').limb([c[0],.46,s*1.1],[c[0],.46,s*1.14],.08,.08,S,'steel',10);
        for(const q of[-.17,.17])m.limb([c[0]+q,.24,s*.9],[c[0]+q*.9,.66,s*.9],.03,.03,D,'steel',6)}
      m.cb(x,.6,s*1.02,1.75,.13,.12,D,'paint').cb(x,.33,s*1.02,.62,.1,.12,D,'paint');this.bar(m,[x-.62,.56,s*1.02],[x-.28,.34,s*1.02],.1,.09,D);this.bar(m,[x+.62,.56,s*1.02],[x+.28,.34,s*1.02],.1,.09,D);
      for(const q of[-.17,0,.17])for(let k=0;k<3;k++)m.limb([x+q,.38+k*.06,s*1.02],[x+q,.405+k*.06,s*1.02],.062,.062,S,'steel',7)}
    for(const a of[-.62,.62])m.limb([x+a,.46,-.8],[x+a,.46,.8],.06,.06,S,'steel',10);m.cb(x,.55,0,.4,.2,2,D,'paint')},
  coupler0(m,x){const s=Math.sign(x);m.cb(x+s*.12,.62,0,.34,.2,.2,this.INK,'steel').cb(x+s*.32,.62,.05,.16,.26,.22,this.STEEL,'steel');for(const z of[-.42,.42]){let p=[x,.62,z];for(let i=1;i<=5;i++){const q=[x+s*i*.07,.62-Math.sin(i/5*3.14)*.2,z];m.limb(p,q,.025,.025,this.DARK,'plain',6);p=q}}},
  car(type,hex){
    const m=new Mesher(),D=this.INK,S=this.STEEL,L=9,W=2.8,b=(x,y,z,w,h,d,c,mt='paint',rx=0,rz=0)=>m.cb(x,y+h/2,z,w,h,d,c,mt,rx,rz);
    for(const s of[-1,1]){this.bogie(m,s*2.95);this.coupler(m,s*4.55)}
    if(type==='box'){
      const cor=(x,z,w,d,y=.42,h=2.5)=>m.box(x-w/2,y,z-d/2,x+w/2,y+h,z+d/2,'metal',hex,0);
      m.box(-L/2,.06,-1.1,L/2,.3,1.1,'paint',D,0);m.box(-L/2,.3,-1.3,L/2,.4,1.3,'wood',0x9a8468,0);
      for(const s of[-1,1]){b(0,.26,s*1.38,L+.06,.18,.1,D);b(0,2.88,s*1.37,L+.06,.16,.14,hex);cor(s*4.43,0,.08,2.66);b(s*4.44,.3,1.33,.16,2.72,.16,hex);b(s*4.44,.3,-1.33,.16,2.72,.16,hex);
        for(const q of[-1,1]){cor(q*3.05,s*1.33,2.8,.06);for(let i=0;i<4;i++)b(q*(1.68+i*.9),.4,s*1.395,.09,2.5,.07,hex);
          // باب منزلق معلّق على سكة
          cor(q*2.45,s*1.47,1.7,.05,.5,2.25);b(q*2.45,.5,s*1.5,1.72,.09,.05,D);b(q*2.45,2.68,s*1.5,1.72,.09,.05,D);b(q*1.63,.5,s*1.5,.08,2.25,.05,D);b(q*3.27,.5,s*1.5,.08,2.25,.05,D);this.bar(m,[q*1.66,.55,s*1.505],[q*3.24,2.68,s*1.505],.05,.03,D);b(q*1.78,1.45,s*1.53,.05,.35,.05,S,'steel');for(const w of[-.55,.55])m.limb([q*2.45+w,2.82,s*1.45],[q*2.45+w,2.82,s*1.53],.07,.07,S,'steel',10);
          // تجويف العجلات داخل العربة
          b(q*2.95,.38,s*1.05,2.2,.5,.5,0x57606a)}
        b(0,2.76,s*1.5,6.8,.07,.09,D);this.sign(m,'box',[s*2.45,1.9,s*1.545],1.4,.35,s>0?0:Math.PI);this.ladder(m,s*4.52,s*.95,.45,2.95,s,0,S);b(s*4.52,1.2,-s*.5,.12,.5,.5,D);m.limb([s*4.62,1.45,-s*.5],[s*4.65,1.45,-s*.5],.22,.22,S,'steel',16)}
      // سقف مقوّس بأضلاع وممشى
      const R=[[-1.44,3.02],[-1.05,3.16],[-.5,3.25],[.5,3.25],[1.05,3.16],[1.44,3.02]];for(let i=0;i<5;i++){const a=R[i],c=R[i+1];const w=Math.hypot(c[0]-a[0],c[1]-a[1]);m.geo(new THREE.BoxGeometry(9.06,.05,w+.03),new THREE.Matrix4().makeRotationX(-Math.atan2(c[1]-a[1],c[0]-a[0])).setPosition(0,(a[1]+c[1])/2,(a[0]+c[0])/2),'paint',hex);for(let k=0;k<9;k++)this.bar(m,[-4.4+k*1.1,a[1]+.03,a[0]],[-4.4+k*1.1,c[1]+.03,c[0]],.07,.05,hex)}
      for(const s of[-.17,0,.17])b(0,3.32,s,9,.03,.13,0x8a7a62,'wood');m.box(-4.5,2.96,-1.36,4.5,3.0,1.36,'wood',0x5f5344,0);
    }else if(type==='flat'){
      m.box(-L/2,.84,-1.36,L/2,1.05,1.36,'wood',0xa08a6c,0);for(const s of[-1,1]){b(0,.68,s*1.36,L,.3,.12,hex);b(s*4.47,.68,0,.12,.36,W,hex);for(let i=0;i<8;i++)b(-3.95+i*1.13,.7,s*1.45,.12,.26,.07,D);for(const x of[-1.45,.35])b(x,1.02,s*1.36,.09,1.05,.07,D)}
      for(const z of[-.45,.45]){b(0,.42,z,4,.3,.12,D);this.bar(m,[-2.4,.6,z],[-1,.3,z],.08,.08,D);this.bar(m,[2.4,.6,z],[1,.3,z],.08,.08,D)}b(.2,.28,.95,1.1,.3,.35,D);m.limb([-1,.45,-.95],[.3,.45,-.95],.17,.17,D,'paint',16);
      // أنابيب مجوّفة مربوطة
      const pipe=(x,y)=>{m.limb([x,y,-1.2],[x,y,1.2],.3,.3,0x9a9f9b,'steel',24);for(const s of[-1,1])m.limb([x,y,s*1.2],[x,y,s*1.206],.24,.24,0x0c0d0e,'plain',20)};pipe(-.95,1.35);pipe(-.33,1.35);pipe(-.64,1.89);for(const z of[-.7,.7]){this.bar(m,[-1.4,1.1,z],[-.95,1.95,z],.03,.07,0xb8892c,'plain');this.bar(m,[-.95,2.0,z],[-.38,2.2,z],.03,.07,0xb8892c,'plain');this.bar(m,[-.35,2.2,z],[.3,1.1,z],.03,.07,0xb8892c,'plain')}
    }else if(type==='tank'){
      b(0,.68,0,L,.24,.7,D);for(const s of[-1,1]){b(0,.7,s*1.3,L,.14,.1,D);b(s*4.44,.66,0,.14,.3,2.7,D);b(s*3,.8,0,.5,.5,2.1,D)}
      m.limb([-3.95,1.95,0],[3.95,1.95,0],1.2,1.2,hex,'paint',36);for(const s of[-1,1]){m.ball(s*3.95,1.95,0,.42,1.2,1.2,hex,'paint',30);m.limb([s*3.93,1.95,0],[s*3.99,1.95,0],1.225,1.225,hex,'paint',36)}
      for(const a of[-2,2,0])m.limb([a-.02,1.95,0],[a+.02,1.95,0],1.212,1.212,hex,'paint',36);for(const a of[-3,3])m.limb([a-.09,1.95,0],[a+.09,1.95,0],1.23,1.23,D,'paint',36);
      m.limb([0,3.05,0],[0,3.4,0],.42,.42,hex,'paint',20).limb([0,3.4,0],[0,3.46,0],.47,.47,D,'paint',20);for(let i=0;i<8;i++){const a=i*.785;m.limb([Math.cos(a)*.41,3.44,Math.sin(a)*.41],[Math.cos(a)*.41,3.5,Math.sin(a)*.41],.03,.03,S,'steel',6)}m.limb([.75,3.05,0],[.75,3.35,0],.09,.09,S,'steel',10);
      for(const s of[-1,1]){b(s*1.35,3.16,0,1.5,.04,.8,0x4d5355,'steel');this.rail(m,[[s*2.05,3.18,-.4],[s*.65,3.18,-.4]],.55,S);this.rail(m,[[s*2.05,3.18,.4],[s*.65,3.18,.4]],.55,S);this.ladder(m,.0,s*1.28,.7,3.1,0,s,S);m.box(-3.95,1.62,s*1.2,3.95,1.64,s*1.215,'paint',D,0);
        for(const q of[-1,1]){const y=2.05;this.sign(m,q>0?'tank':'flame',[q*(s>0?1:-1)*1.45,y,s*1.236],q>0?1.7:.62,q>0?.42:.62,s>0?0:Math.PI)}}
      m.limb([0,.35,0],[0,.8,0],.14,.14,S,'steel',12).limb([0,.42,-.5],[0,.42,.5],.09,.09,S,'steel',10);m.limb([.0,.42,.5],[0,.42,.56],.17,.17,0x8a2f22,'paint',14);
    }else{ // قاطرة ديزل: الكابينة عند ‎-X وغطاء المحرك نحو ‎+X
      const C2=0xe6d6b4,G='glass';b(0,.72,0,L,.2,2.74,D);b(0,.64,0,L,.1,2.4,D);for(const s of[-1,1]){b(0,.86,s*1.36,L,.09,.07,C2);b(s*4.5,.3,0,.14,.62,2.72,hex);this.sign(m,'haz',[s*4.576,.62,0],2.7,.3,s*Math.PI/2);for(const z of[-1.15,1.15])for(let i=0;i<3;i++)b(s*4.4-s*i*.0,.22+i*.22,z,.34,.04,.42,D)}
      for(const s of[-1,1])for(let i=0;i<5;i++)this.bar(m,[s*4.55,.3,-1.1+i*.55],[s*4.78,.1,-1.1+i*.55],.4,.05,D);
      b(0,.22,0,2.6,.5,2.2,D);for(const s of[-1,1]){m.limb([-.9,.5,s*1.18],[.9,.5,s*1.18],.18,.18,S,'paint',16);for(const q of[-.9,.9])m.ball(q,.5,s*1.18,.08,.18,.18,S,'paint',12)}
      // غطاء المحرك بأبواب وشبك تبريد
      b(1.35,.92,0,5.9,1.72,1.9,hex);b(1.35,2.6,0,5.9,.14,1.66,hex);b(4.32,.95,0,.14,1.55,1.66,hex);m.box(-1.6,1.42,-.965,4.3,1.6,.965,'paint',C2,0);
      for(const s of[-1,1]){for(let i=0;i<6;i++){const x=-1.05+i*.78;b(x,1.68,s*.962,.7,.82,.03,hex);m.limb([x+.27,2.05,s*.98],[x+.27,2.18,s*.98],.018,.018,S,'steel',6);for(const y of[1.76,2.42])b(x-.33,y-.04,s*.982,.05,.08,.025,S,'steel');if(i<4)for(let k=0;k<6;k++)b(x-.04,1.84+k*.085,s*.985,.44,.028,.03,D,'paint',s*.5)}
        b(3.95,1.64,s*.965,.72,.9,.04,D,'steel');for(let k=0;k<10;k++)b(3.95,1.68+k*.086,s*.992,.7,.03,.03,S,'steel');
        this.rail(m,[[-1.5,.92,s*1.32],[4.35,.92,s*1.32]],.95,C2);m.limb([4.4,.92,s*1.32],[4.4,1.87,s*1.32],.02,.02,C2,'plain',6)}
      m.limb([3.6,2.74,0],[3.6,2.82,0],.62,.62,D,'steel',26);
      m.limb([1.1,2.72,0],[1.1,3.14,0],.17,.15,D,'steel',16).limb([1.1,3.14,0],[1.1,3.18,0],.19,.19,D,'steel',16).limb([1.1,3.18,0],[1.1,3.185,0],.13,.13,0x050505,'plain',12);b(2.2,2.74,0,1,.16,.7,D);
      // الكابينة: أعمدة وزجاج غائر
      const cx=-2.75,cw=2.3,hz=1.32;b(cx,.92,0,cw,1.28,2.64,hex);m.box(cx-cw/2-.004,1.42,-hz-.004,cx+cw/2+.004,1.6,hz+.004,'paint',C2,0);for(const a of[-1,1])for(const s of[-1,1])b(cx+a*(cw/2-.08),2.18,s*(hz-.08),.16,.95,.16,hex);for(const s of[-1,1]){b(cx,2.18,s*(hz-.08),.1,.95,.14,hex);b(cx+s*(cw/2-.08),2.18,0,.14,.95,.12,hex);m.box(cx-cw/2+.1,2.18,s*(hz-.09)-.02,cx+cw/2-.1,3.12,s*(hz-.09)+.02,G,0x223036,0);m.box(cx+s*(cw/2-.09)-.02,2.18,-hz+.1,cx+s*(cw/2-.09)+.02,3.12,hz-.1,G,0x223036,0);b(cx,2.12,s*(hz+.02),cw-.1,.07,.1,C2);b(cx,3.12,s*(hz+.09),cw+.1,.05,.3,D,'paint',s*.25)}
      b(cx,3.1,0,cw+.28,.12,2.86,D);b(cx,3.21,0,cw+.05,.1,2.2,D);b(cx,3.3,0,cw-.2,.06,1.4,D);for(const z of[-.12,.12])m.limb([cx+.2,3.45,z],[cx-.35,3.48,z],.03,.08,0xb39a55,'steel',12);b(cx+.75,3.36,.5,.5,.16,.4,D);m.limb([cx+.5,3.35,-.6],[cx+.5,3.55,-.6],.07,.06,0xd98a1e,'plain',12);
      // المقدمة القصيرة والأنوار
      b(-4.12,.92,0,.6,1.18,1.7,hex);m.box(-4.425,1.42,-.85,-3.9,1.6,.85,'paint',C2,0);for(const z of[-.5,.5]){m.limb([-4.4,1.86,z],[-4.47,1.86,z],.13,.13,D,'steel',16).limb([-4.47,1.86,z],[-4.475,1.86,z],.1,.1,0xffedc2,'glow',16);m.limb([4.38,2.3,z*.4],[4.42,2.3,z*.4],.1,.1,0xffedc2,'glow',14)}
      this.rail(m,[[-4.4,.92,-1.3],[-4.4,.92,-.95]],.9,C2,.4);this.rail(m,[[-4.4,.92,.95],[-4.4,.92,1.3]],.9,C2,.4);for(const s of[-1,1])for(const q of[-1,1])m.limb([-3.96,.95,s*1.36],[-3.96,2.1,s*1.36],.02,.02,C2,'plain',6);
      for(const s of[-1,1]){this.sign(m,'loco',[cx,1.86,s*(hz+.006)],1.3,.33,s>0?0:Math.PI)}
    }return m},
  // ——— رافعة الحاويات: الذراع تمتد نحو ‎-Z المحلي (البحر) ———
  crane(){
    const m=new Mesher(),h=0xb5432a,D=this.INK,S=this.STEEL,X=4.6,Z=3.4,H=17,C2=0xe6d6b4,bx=(a,b,w,c=h)=>this.bar(m,a,b,w,w,c);
    for(const x of[-X,X]){for(const z of[-Z,Z]){bx([x,1.5,z],[x,H,z*.86],.75);m.cb(x,1.35,z,1.1,.5,1.1,h,'paint').cb(x,.95,z,2.6,.5,.7,D,'paint');for(const q of[-.85,-.3,.3,.85])m.limb([x+q,.42,z-.18],[x+q,.42,z+.18],.36,.36,S,'steel',20);for(const s of[-1,1])this.sign(m,'haz',[x,2.4,z+s*.381],.74,.5,s>0?0:Math.PI);m.cb(x,6.2,z*.96,.95,.18,.95,h,'paint').cb(x,11.8,z*.9,.95,.18,.95,h,'paint')}
      bx([x,6.2,-Z*.95],[x,6.2,Z*.95],.6);bx([x,H,-Z],[x,H,Z],.75);bx([x,6.4,-Z*.94],[x,H-.4,Z*.87],.32);bx([x,1.7,Z],[x,6,-Z*.95],.26)}
    for(const z of[-Z*.86,Z*.86]){bx([-X,H,z],[X,H,z],.8);bx([-X,6.2,z*1.1],[X,6.2,z*1.1],.45)}for(const s of[-1,1])bx([s*X,11.8,Z*.9],[-s*X,H-.4,Z*.87],.2);
    m.box(-X,0,-Z-.7,X,.02,-Z-.62,'steel',S,0);m.box(-X,0,Z+.62,X,.02,Z+.7,'steel',S,0);
    // الذراع المزدوجة الشبكية
    for(const x of[-1.5,1.5])this.truss(m,x,H+.5,-26,15,.9,1.5,19,h,.17);for(let i=0;i<9;i++)bx([-1.5,H+2,-25.5+i*5],[1.5,H+2,-25.5+i*5],.2);
    // إطار القمة وكوابل الشد
    for(const x of[-1.5,1.5]){bx([x*1.9,H+.4,-Z*.86],[x*.6,H+12,0],.45);bx([x*1.9,H+.4,Z*.86],[x*.6,H+12,0],.4);for(const z of[-25,-15])m.limb([x*.6,H+12,0],[x,H+2.1,z],.07,.07,D,'plain',6);m.limb([x*.6,H+12,0],[x,H+2.1,14.2],.08,.08,D,'plain',6)}
    bx([-.9,H+12,0],[.9,H+12,0],.5);bx([-1.9,H+6,-1.4],[1.9,H+6,-1.4],.25);m.limb([0,H+12.2,0],[0,H+12.7,0],.12,.12,0xff3a20,'glow',10);for(const x of[-1.5,1.5])m.limb([x,H+2.1,-26],[x,H+2.5,-26],.12,.12,0xff3a20,'glow',10);
    // غرفة المحركات
    m.box(-2.4,H+2.1,6,2.4,H+5.2,14,'metal',C2,0);m.cb(0,H+5.35,10,5.1,.25,8.4,D,'paint');for(const s of[-1,1]){for(let i=0;i<3;i++){m.box(s*2.4-.03,H+3.4,7+i*2.4,s*2.4+.03,H+4.4,8.2+i*2.4,'glass',0x223036,0);m.cb(s*2.42,H+3.35,7.6+i*2.4,.1,.08,1.4,D,'paint')}this.sign(m,'crane',[s*2.44,H+4.75,10],3.4,.7,s*Math.PI/2)}for(const z of[8,12])m.limb([1.2,H+5.4,z],[1.2,H+6.1,z],.35,.35,S,'steel',16);
    this.rail(m,[[-2.7,H+2.05,5.4],[2.7,H+2.05,5.4],[2.7,H+2.05,14.6],[-2.7,H+2.05,14.6],[-2.7,H+2.05,5.4]],1,C2,1.6);m.box(-2.75,H+2,5.35,2.75,H+2.08,14.65,'steel',0x4d5355,0);this.rail(m,[[2.35,H+.6,-26],[2.35,H+.6,5]],1,C2,2);m.box(1.95,H+.55,-26,2.4,H+.6,5,'steel',0x4d5355,0);
    // سلّم متعرج على الساق
    for(let i=0;i<4;i++){const y=1.6+i*3.9,s=i%2?1:-1,x=X+.95;this.bar(m,[x,y,-s*1.9],[x,y+3.9,s*1.9],.6,.08,0x4d5355,'steel');this.rail(m,[[x+.3,y,-s*1.9],[x+.3,y+3.9,s*1.9]],.95,C2,1.2);m.box(x-.4,y+3.86,s*1.9-.5,x+.4,y+3.94,s*1.9+.5,'steel',0x4d5355,0)}
    for(const x of[-X,X])for(const z of[-Z,Z]){m.cb(x,H-1,z*1.02,.6,.35,.2,D,'paint').cb(x,H-1,z*1.06,.5,.26,.04,0xfff0c8,'glow')}
    this.sign(m,'load',[0,H,-Z*.86-.41],4.4,.62,Math.PI);this.sign(m,'load',[0,H,Z*.86+.41],4.4,.62);return m},
  // عربة الرفع المتحركة مع الكابينة والحاوية
  trolley(){const m=new Mesher(),D=this.INK,S=this.STEEL,H=17;m.cb(0,H+.35,0,2.5,.35,2.6,D,'paint');for(const x of[-1,1])for(const z of[-1,1])m.limb([x*1.05,H+.35,z*.95],[x*1.35,H+.35,z*.95],.24,.24,S,'steel',16);
    m.cb(-1.2,H-1.5,2,1.7,.15,1.8,D,'paint').cb(-1.2,H+.1,2,1.8,.14,1.9,0xe6d6b4,'paint').box(-2,H-1.42,1.15,-.4,H+.05,2.85,'glass',0x24363d,0);for(const x of[-2,-.4])for(const z of[1.15,2.85])m.cb(x,H-.7,z,.1,1.55,.1,0xe6d6b4,'paint');
    return m},
  // الملقاط والحاوية: قاع الحاوية عند الصفر
  grab(){const m=new Mesher(),Y=0xd0a03a,S=this.STEEL;m.cb(0,3,0,1.9,.4,1.6,Y,'paint').cb(0,2.75,0,6,.22,.5,Y,'paint');for(const x of[-2.95,2.95]){m.cb(x,2.72,0,.25,.25,2.45,Y,'paint');for(const z of[-1.16,1.16])m.cb(x,2.6,z,.16,.3,.16,S,'steel')}for(const x of[-.85,.85])for(const z of[-.6,.6])m.limb([x,3.2,z-.06],[x,3.2,z+.06],.17,.17,S,'steel',12);return m},
  load(hex){const m=new Mesher(),S=this.STEEL;
    m.box(-3.05,0,-1.25,3.05,2.6,1.25,'metal',hex,0);for(const x of[-3.03,3.03])for(const z of[-1.23,1.23])m.cb(x,1.3,z,.14,2.64,.14,hex,'paint');for(const z of[-1.23,1.23])for(const q of[.06,2.54])m.cb(0,q,z,6.1,.14,.14,hex,'paint');for(const z of[-.75,-.25,.25,.75])m.limb([3.09,.15,z],[3.09,2.5,z],.025,.025,S,'steel',5);for(const z of[-1,1])this.sign(m,'load',[0,.6,z*1.256],2.6,.4,z>0?0:Math.PI);return m},
  cables(){const m=new Mesher();for(const x of[-.85,.85])for(const z of[-.6,.6])m.limb([x,0,z],[x,-1,z],.032,.032,this.DARK,'plain',5);return m},
  // مقطورة تنتظر تحت الرافعة
  trailer(){const m=new Mesher(),D=this.INK,S=this.STEEL;for(const z of[-.45,.45])m.cb(0,.95,z,7.2,.28,.14,D,'paint');for(const x of[-3,-1,1,3])m.cb(x,1.06,0,.2,.14,2.4,0xa03c26,'paint');for(const x of[-2.7,-1.6])for(const z of[-1,1]){m.limb([x,.48,z-.16],[x,.48,z+.16],.48,.48,0x1a1a1a,'rubber',18).limb([x,.48,z*1.17],[x,.48,z*1.19],.24,.24,S,'steel',12)}for(const z of[-.7,.7])m.cb(2.4,.45,z,.14,.9,.14,S,'steel').cb(2.4,.04,z,.4,.06,.3,S,'steel');for(const z of[-1.1,1.1])m.cb(-3.62,.9,z,.05,.16,.3,0xff3a20,'glow');return m},
  // ——— آلة الحصار: هيكل مدرّع بمفاصل ظاهرة ———
  bot(o){
    if(o.bot===4)return this.walker(o);
    const A=o.cloth,V=0x24292b,G=o.gear,RUN=o.bot===2,GUN=o.bot===3,E=o.heavy?0xffa02a:RUN?0xffd84a:GUN?0x5fe0ff:0xff4022,S=0x8d9394,R={},P='paint',K='gun';
    let m=new Mesher();
    // الجذع: صفائح صدر مائلة، بطن مفصّل، نواة مضيئة، مشعّات خلفية
    m.cb(0,.36,.01,.36,.3,.24,V,K).cb(0,.44,-.1,.36,.17,.1,A,P,-.28).cb(0,.28,-.12,.26,.14,.07,A,P,.3).cb(0,.52,.02,.3,.07,.24,A,P);for(const s of[-1,1])m.cb(s*.165,.34,-.06,.07,.24,.17,A,P,0,s*.14).cb(s*.11,.49,-.145,.07,.02,.03,E,'glow').limb([s*.1,.23,-.02],[s*.07,.04,0],.024,.024,S,K,10).limb([s*.13,.2,.06],[s*.09,.02,.05],.016,.016,V,K,8);
    m.limb([0,.36,-.145],[0,.36,-.172],.052,.046,V,K,16).limb([0,.36,-.172],[0,.36,-.176],.034,.034,E,'glow',14);for(let i=0;i<4;i++)m.limb([0,.04+i*.045,.0],[0,.065+i*.045,.0],.085,.085,V,K,16);m.cb(0,.0,0,.24,.11,.18,V,K).cb(0,.0,-.095,.14,.1,.04,A,P);
    m.cb(0,.37,.18,.28,.28,.12,V,K);for(let i=0;i<5;i++)m.cb(0,.27+i*.05,.25,.22,.016,.05,S,K);    if(RUN)for(let i=0;i<4;i++)m.cb(0,.5-i*.11,.27,.03,.12,.14,G,P,.7);
    if(GUN){m.limb([-.12,.42,.31],[.12,.42,.31],.13,.13,G,P,18);for(const s of[-1,1])m.limb([s*.12,.42,.31],[s*.16,.42,.31],.09,.05,S,K,14);m.limb([.1,.52,.3],[.24,.5,.1],.02,.02,V,K,6)}
    if(!RUN)for(const s of[-1,1])m.limb([s*.12,.46,.2],[s*.15,.68,.24],.032,.026,V,K,12).limb([s*.15,.68,.24],[s*.151,.685,.241],.018,.018,E,'glow',10).ball(s*.21,.44,0,.075,.075,.075,V,K,14);
    for(const s of[-1,1]){let p=[s*.06,.52,.1];for(let i=1;i<=4;i++){const q=[s*(.06+i*.012),.52+Math.sin(i*.8)*.05,.1-i*.022];m.limb(p,q,.011,.011,0x7a2a1c,K,5);p=q}}
    if(o.heavy){m.cb(0,.4,-.2,.3,.26,.05,G,P,-.1).cb(0,.62,.12,.42,.05,.12,G,P);for(const s of[-1,1])m.cb(s*.22,.62,.12,.06,.16,.1,G,P)}
    R.torso=m;
    // الرأس: خوذة مائلة وشق استشعار وعدسة جانبية
    m=new Mesher();m.limb([0,-.05,.01],[0,.05,.01],.045,.05,V,K,12).cb(0,.12,.01,.17,.15,.2,V,K).cb(0,.185,-.01,.19,.07,.22,A,P,-.12).cb(0,.06,-.09,.13,.07,.06,A,P,.35).cb(0,.128,-.105,.15,.032,.02,E,'glow').cb(0,.128,-.1,.178,.056,.02,0x0a0c0d,K);for(const s of[-1,1])m.cb(s*.1,.11,.01,.03,.12,.15,A,P,0,-s*.1).limb([s*.1,.13,.03],[s*.125,.13,.03],.035,.03,V,K,12);
    m.limb([.055,.15,-.1],[.055,.15,-.135],.024,.02,V,K,12).limb([.055,.15,-.135],[.055,.15,-.137],.015,.015,E,'glow',10).limb([-.08,.2,.07],[-.1,.42,.1],.007,.003,V,K,5).limb([-.05,.2,.08],[-.06,.33,.1],.006,.003,V,K,5);R.head=m;
    // الذراع: كتف مدرّع، مكبس، مخلب ثلاثي
    const arm=s=>{const a=new Mesher();a.ball(0,0,0,.062,.062,.062,V,K,14).cb(s*.045,.045,0,.15,.075,.2,G,P,0,-s*.3).cb(s*.085,-.02,0,.045,.13,.17,A,P,0,-s*.14).limb([s*.02,-.02,0],[s*.05,-.24,.02],.04,.034,V,K,12).limb([s*.06,-.06,.05],[s*.075,-.22,.055],.014,.014,S,K,8);
      if(o.heavy)a.cb(s*.07,.1,0,.18,.05,.24,G,P,0,-s*.3);return a},fore=s=>{const a=new Mesher();
      if(GUN&&s>0){a.ball(0,0,0,.055,.055,.055,S,K,14).cb(0,0,-.2,.15,.16,.32,A,P).cb(0,.09,-.16,.08,.05,.2,G,P).limb([0,0,-.34],[0,0,-.62],.05,.045,V,K,16);for(let i=0;i<3;i++)a.limb([0,0,-.4-i*.07],[0,0,-.425-i*.07],.066,.066,S,K,16);a.limb([0,0,-.62],[0,0,-.66],.062,.066,V,K,16).limb([0,0,-.66],[0,0,-.664],.042,.042,E,'glow',14);for(const q of[-1,1])a.cb(q*.078,0,-.2,.012,.03,.2,E,'glow');return a}
      if(RUN){a.ball(0,0,0,.045,.045,.045,S,K,12).cb(0,0,-.13,.07,.08,.24,A,P).limb([0,0,0],[0,0,-.28],.026,.03,V,K,10);for(const q of[-.018,.018])a.geo(new THREE.CylinderGeometry(.004,.05,.46,4),new THREE.Matrix4().makeRotationX(-Math.PI/2).scale(V3(.25,1,1)).setPosition(q,.0,-.5),K,0xd4d6d2);return a}
     a.ball(0,0,0,.048,.048,.048,S,K,14).cb(0,-.015,-.14,.095,.1,.24,A,P).cb(0,.04,-.15,.06,.03,.2,G,P).limb([0,0,0],[0,0,-.3],.03,.038,V,K,12).limb([s*.055,.01,-.04],[s*.052,.0,-.26],.013,.013,S,K,8).limb([0,0,-.29],[0,0,-.33],.05,.05,V,K,14);
      for(let i=0;i<3;i++){const t=i*2.094+Math.PI/2,c=Math.cos(t),q=Math.sin(t);a.ball(c*.042,q*.042,-.335,.018,.018,.018,S,K,8).limb([c*.042,q*.042,-.335],[c*.075,q*.075,-.42],.015,.012,V,K,8).limb([c*.075,q*.075,-.42],[c*.018,q*.018,-.55],.013,.002,0xc9ccc8,K,8)}a.limb([0,0,-.33],[0,0,-.335],.022,.022,E,'glow',10);return a};
    R.arm=[arm(-1),arm(1)];R.fore=[fore(-1),fore(1)];
    m=new Mesher();m.limb([-.055,0,0],[.055,0,0],.07,.07,V,K,16).limb([0,0,0],[0,-.42,0],.05,.04,V,K,12).cb(0,-.19,-.045,.13,.26,.07,A,P,.05).cb(0,-.17,.05,.1,.2,.05,A,P).limb([0,-.08,.075],[0,-.36,.06],.017,.017,S,K,8).limb([-.06,-.42,0],[.06,-.42,0],.058,.058,S,K,16).cb(0,-.41,-.065,.1,.12,.04,G,P,.1);R.thigh=m;
    m=new Mesher();m.limb([0,0,0],[0,-.38,.01],.038,.03,V,K,12).cb(0,-.18,-.035,.115,.27,.075,A,P,-.07).cb(0,-.1,.055,.08,.15,.05,V,K).limb([0,-.05,.07],[0,-.36,.05],.014,.014,S,K,8).limb([-.045,-.385,0],[.045,-.385,0],.042,.042,S,K,14).cb(0,-.425,-.03,.12,.045,.18,V,K);for(const s of[-1,1])m.cb(s*.038,-.43,-.15,.05,.04,.12,A,P,.1);m.cb(0,-.43,.085,.05,.04,.08,A,P,-.15);if(o.heavy)m.cb(0,-.2,-.08,.14,.2,.03,G,P,-.07);R.shin=m;
    return this.rig([R.torso,R.head,R.arm[0],R.fore[0],R.arm[1],R.fore[1],R.thigh,R.shin,R.thigh,R.shin])},
  // دمج القطع في شبكة واحدة لكل خامة، ولكل قطعة عظمتها
  rig(parts){const out={};parts.forEach((p,i)=>{for(const k in p.b){const b=p.b[k],o=out[k]||(out[k]={p:[],n:[],u:[],c:[],j:[],w:[]});for(const q of['p','n','u','c'])for(const v of b[q])o[q].push(v);for(let v=0;v<b.p.length/3;v++){o.j.push(i,0,0,0);o.w.push(1,0,0,0)}}});
    return Object.keys(out).map(k=>{const o=out[k],g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(o.p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(o.n,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(o.u,2));g.setAttribute('color',new THREE.Float32BufferAttribute(o.c,3));g.setAttribute('skinIndex',new THREE.Uint16BufferAttribute(o.j,4));g.setAttribute('skinWeight',new THREE.Float32BufferAttribute(o.w,4));g.boundingSphere=new THREE.Sphere(V3(0,1,0),1.5);
      const M=this.sk||(this.sk={}),m=M[k]||(M[k]=(o=>{const s=Mats.get(k),c=s.clone();c.opacity=.5;return s.userData.nk?Neon.patch(c,s.userData.nk,60):c})());m.skinning=true;if(k!=='glow'){m.envMapIntensity=1.8;m.color.setScalar(k==='paint'?1.5:1.25)}return[g,m,k]})},
  build(o){
    if(o.bot===4)return this.buildWalker(o);
    const G2=()=>new THREE.Group(),root=G2(),hips=G2(),torso=G2(),head=G2(),legs=[],arms=[];hips.position.y=.9;torso.position.y=.04;head.position.y=.56;root.add(hips);hips.add(torso);torso.add(head);
    for(const s of[-1,1]){const t=G2(),k=G2(),u=G2(),f=G2();t.position.set(s*.1,-.02,0);k.position.y=-.42;t.add(k);hips.add(t);legs.push([t,k]);u.position.set(s*.23,.44,0);f.position.set(s*.05,-.24,.02);u.add(f);torso.add(u);arms.push([u,f])}
    const bones=[torso,head,...arms[0],...arms[1],...legs[0],...legs[1]],skel=new THREE.Skeleton(bones,bones.map(()=>new THREE.Matrix4()));
    for(const[g,m]of bodyParts(o)){const q=new THREE.SkinnedMesh(g,m);q.bind(skel,new THREE.Matrix4());root.add(q)}
    return{root,hips,torso,head,legs,arms,skel,kind:o.bot,muzzle:null,ph:rnd(6)}}
};
World.prototype.car=function(x,z,type,hex){
  (this.cars=this.cars||[]).push({x:x*this.f,z:z*this.f,g:type==='loco'?new THREE.Color(.03,.3,.42):null});
  const f=this.f,g={ghost:1},L=9,W=2.8;this.m.append(Mach.car(type,hex||0x4d5c50),new THREE.Matrix4().makeRotationY(f<0?Math.PI:0).setPosition(x*f,0,z*f));
  if(type==='loco'){
    const l=Mach.live(this),fan=new Mesher(),o=new THREE.Group();for(let i=0;i<6;i++)Mach.bar(fan,[Math.cos(i*1.047)*.1,0,Math.sin(i*1.047)*.1],[Math.cos(i*1.047)*.56,.02,Math.sin(i*1.047)*.56],.16,.02,Mach.STEEL,'steel');
    const q=fan.build(false);q.position.set((x+3.6)*f,2.86,z*f);this.group.add(q);l.push(t=>{q.rotation.y=t*9});
    for(const s of[-.5,.5]){const b=new THREE.Mesh(Mach.cone(),Mach.beam(this.theme.night));b.position.set((x-4.5)*f,1.86,(z+s)*f);b.rotation.y=f<0?Math.PI:0;this.group.add(b)}
    // محرك دائر: دخان متقطع وهدير خافت
    let n=0,h=0;const e=V3((x+1.1)*f,3.25,z*f);l.push((t,dt)=>{if(!dt||G.state!=='play')return;const d=e.distanceTo(G.cam.position);if(t>n){n=t+(S.set.q?.5:1);if(d<55)FX.puff(V3(e.x+rnd(-.05,.05),e.y,e.z),.22,1.5,2.4,0x4a4644,false,1.1)}if(t>h&&d<30){h=t+.34;Mach.sEngine(e)}});
  }
  // التصادم كما كان
  if(type==='box'){this.P(x,0,z,L,.4,W-.5,'wood',0,g);this.P(x,.32,z,L,.08,W,'wood',0,g);this.P(x,3,z,L+.1,.14,W+.1,'metal',0,g);for(const s of[-1,1]){this.P(x+s*(L/2-.06),.4,z,.12,2.6,W,'metal',0,g);for(const q of[-1,1])this.P(x+s*3.05,.4,z+q*(W/2-.06),2.9,2.6,.12,'metal',0,g)}this.crate(x-3.4,z-.5,1,.4)}
  else if(type==='flat'){this.P(x,.5,z,L,.55,W,'wood',0,g);this.P(x,0,z,L-1,.5,1.4,'plain',0,g);this.crate(x-2.6,z,1.3,1.05);this.crate(x+2.7,z+.2,1.1,1.05)}
  else{this.P(x,0,z,L,3.1,type==='tank'?2.4:2.5,'metal',0,g);if(type==='tank')(this.tanks=this.tanks||[]).push({x:x*f,z:z*f,hp:0,jets:[],cool:0})}
};
World.prototype.crane=function(x,z){
  x*=this.f;z*=this.f;const sea=z<0,r=z>0?Math.PI:0,A=new THREE.Matrix4().makeRotationY(r).setPosition(x,0,z),night=this.theme.night;this.m.append(Mach.crane(),A);this.m.append(Mach.trailer(),A);
  const o=new THREE.Group(),t=Mach.trolley().build(true),g=Mach.grab().build(true),c=Mach.load(CC[sea?1:5]).build(true),w=Mach.cables().build(false),l=Mach.live(this);o.position.set(x,0,z);o.rotation.y=r;o.add(t,g,c,w);
  const lamp=new THREE.Mesh(new THREE.SphereGeometry(.16,8,6),new THREE.MeshBasicMaterial({color:lin(0xffa21f)}));lamp.position.set(-1.2,17.35,2);t.add(lamp);o.traverse(q=>{if(q.isMesh&&!S.set.q)q.castShadow=false});this.group.add(o);
  // كشافات ليلية وبقعتا ضوء على الرصيف
  if(night)for(const s of[-1,1]){const b=new THREE.Mesh(Mach.cone(),Mach.beam(1));b.scale.set(1.9,2.1,2.1);b.position.set(s*4.6,15.8,3.7);b.rotation.set(0,-Math.PI/2,0);b.rotateZ(1.15);o.add(b);const p=new THREE.Mesh(new THREE.CircleGeometry(4.6,28),Mach.pool());p.rotation.x=-Math.PI/2;p.position.set(s*4.6,.06,7);p.scale.set(1,1.25,1);o.add(p)}
  // دورتان متعاقبتان: من المقطورة إلى السفينة، ثم من السفينة إلى المقطورة
  const HI=11.4,D=sea?8.72:9.6,X=-19.5,KA=[[0,0,HI],[6,0,1.13],[9,0,1.13],[15,0,HI],[25,X,HI],[29,X,D],[32,X,D],[36,X,HI]],KB=[[36,X,HI],[42,X,D],[45,X,D],[49,X,HI],[59,0,HI],[65,0,1.13],[68,0,1.13],[74,0,HI]],K=KA.concat(KB.slice(1)),P=V3(x,6,z);let bp=0,seg=-1;
  l.push((T,dt)=>{const u=(T+(sea?0:37))%74;let i=0;while(u>=K[i+1][0])i++;const a=K[i],b=K[i+1],k=(u-a[0])/(b[0]-a[0]),e=k*k*(3-2*k),Z=lerp(a[1],b[1],e),Y=lerp(a[2],b[2],e),mv=a[1]!==b[1],held=u>7.5&&u<30.5||u>43.5&&u<66.5;
    // تأرجح خفيف مع تسارع العربة
    const sw=(mv?Math.sin(k*6.283)*.045:0)+Math.sin(T*1.3)*.006*(Y>2?1:0);t.position.z=Z;g.position.set(0,Y,Z+sw*(17-Y));g.rotation.x=-sw*.6;if(held){c.position.copy(g.position);c.rotation.copy(g.rotation)}else{const ship=u>=30.5&&u<=43.5;c.position.set(0,ship?D:1.13,ship?X:0);c.rotation.set(0,0,0)}w.position.set(0,17.2,Z);w.rotation.x=sw;w.scale.y=17.2-Y-3.2;lamp.visible=T%1<.55;
    if(dt&&G.state==='play'){if(T>bp&&a[2]!==b[2]){bp=T+1.1;Mach.sBeep(P)}if(i!==seg){if(seg>=0&&a[2]===b[2]&&!mv)Mach.sClank(P);seg=i}}});
};
World.prototype.tick=function(t,dt){for(const f of this.live||[])f(t,dt)};
Object.assign(Mach,{
  live(w){return w.live||(w.live=[])},
  // شعاع مصباح يتلاشى نحو طرفه
  cone(){const g=new THREE.ConeGeometry(1.5,8,20,1,true);g.rotateZ(-Math.PI/2);g.translate(-4,0,0);return g},
  beam(n){return new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,uniforms:{a:{value:n?.075:.02}},vertexShader:'varying float k;varying vec3 n,v;void main(){k=clamp(1.+position.x/8.,0.,1.);n=normalMatrix*normal;vec4 q=modelViewMatrix*vec4(position,1.);v=-q.xyz;gl_Position=projectionMatrix*q;}',fragmentShader:'varying float k;varying vec3 n,v;uniform float a;void main(){float e=abs(dot(normalize(n),normalize(v)));gl_FragColor=vec4(vec3(1.,.85,.6)*a*k*k*e*e*smoothstep(.3,2.,length(v)),1.);}'})},
  // قضبان بمقطع I وصفائح تثبيت وحصى
  track(w,X,z){const f=w.f||1,M=w.m,S=this.STEEL;for(const q of[-.72,.72]){const c=(z+q)*f;M.box(-X,.02,c-.08,X,.035,c+.08,'steel',0x6a5548,0).box(-X,.035,c-.02,X,.075,c+.02,'steel',0x6a5548,0).box(-X,.075,c-.042,X,.105,c+.042,'steel',0xa9adae,0);for(let i=-3;i<=3;i++)M.box(i*10*f-.3,.035,c-.035,i*10*f+.3,.08,c+.035,'steel',0x54483f,0)}
    const n=Math.floor(2*X/1.5);for(let i=0;i<n;i++){const x=(-X+.8+i*1.5)*f,c=z*f;M.box(x-.14,0,c-1.2,x+.14,.05,c+1.2,'wood',[0x6d5140,0x5b4232,0x64503f][i%3],0);for(const q of[-.72,.72])M.box(x-.1,.05,c+q-.15,x+.1,.06,c+q+.15,'steel',0x5d4a3e,0)}
    for(let i=0;i<150;i++){const g=new THREE.OctahedronGeometry(.05+w.r()*.06,0);M.geo(g,new THREE.Matrix4().makeRotationY(w.r()*6).setPosition((w.r()*2-1)*X,.02,(z+(w.r()*2-1)*1.5)*f),'concrete',[0x8d8378,0x6f675e,0xa3998b][i%3])}},
  // جسر معلّق خلف السور يعبره قطار بضائع كل دقيقة تقريبًا
  viaduct(w,Z){const M=w.m,H=10.5,h=0x5a5f60,D=this.INK,R=[new THREE.Matrix4().makeRotationY(Math.PI/2).setPosition(0,0,Z)],t=new Mesher();this.truss(t,0,H-1.7,-98,98,2.6,1.5,28,h,.2);
    for(let i=-6;i<=6;i++){const z=i*14;for(const s of[-1,1]){this.bar(t,[s*2.4,0,z],[s*1.2,H-1.7,z],.4,.4,h);t.box(s*2.4-.6,0,z-.6,s*2.4+.6,.7,z+.6,'concrete',0xb5a591,0)}this.bar(t,[-2.1,1.6,z],[1.5,H-2.6,z],.18,.18,h);this.bar(t,[2.1,1.6,z],[-1.5,H-2.6,z],.18,.18,h);this.bar(t,[-1.8,3.2,z],[1.8,3.2,z],.22,.22,h)}
    t.box(-1.7,H-.12,-98,1.7,H,98,'wood',0x6d5140,0);for(const s of[-.72,.72])t.box(s-.04,H,-98,s+.04,H+.1,98,'steel',0xa9adae,0);for(const s of[-1.65,1.65]){for(const y of[.5,1])t.box(s-.03,H+y-.03,-98,s+.03,H+y+.03,98,'paint',D,0);for(let i=-32;i<=32;i++)t.box(s-.03,H,i*3-.03,s+.03,H+1,i*3+.03,'paint',D,0)}M.append(t,R[0]);
    for(const s of[-1,1])for(let k=0;k<3;k++)M.geo(World.rock(26-k*4,30-k*4,10,k+s*3),new THREE.Matrix4().makeTranslation(s*112,4+k*9,Z-2),'sand',[0xb5694a,0xc98260,0xa85c42][k]);
    // إشارتا السكة: حمراء قبل مرور القطار وأثناءه، وخضراء بعده
    const sig=[];for(const f of[-1,1]){const x=f*31.5,z=f*1.1;M.limb([x,0,z],[x,4.4,z],.07,.06,D,'paint',10).cb(x,4.2,z,.34,1.1,.42,D,'paint').cb(x,.15,z,.5,.3,.5,0xb5a591,'concrete');for(let i=0;i<2;i++)M.limb([x-f*.17,4.5-i*.5,z],[x-f*.36,4.5-i*.5,z],.17,.17,D,'paint',12);for(const[c,y]of[[0xff3020,4.5],[0x35e07a,4]]){const q=new THREE.Mesh(new THREE.CircleGeometry(.13,16),new THREE.MeshBasicMaterial({color:lin(c)}));q.position.set(x-f*.37,y,z);q.rotation.y=-f*Math.PI/2;w.group.add(q);sig.push([q,c===0xff3020])}}
    // القطار العابر
    this.lite=true;const T=new Mesher(),L=S.set.q?[['loco',0x2f5f66],['tank',0x8f8a7c],['box',0x8a4a30],['flat',0x4d5c50],['box',0x54606a]]:[['loco',0x2f5f66],['box',0x8a4a30]];L.forEach((c,i)=>T.append(this.car(...c),new THREE.Matrix4().makeTranslation(i*9.7,0,0)));this.lite=false;
    const g=T.build(false);g.position.set(0,H+.02,Z);g.visible=false;w.group.add(g);const P=V3(0,H,Z);let ck=0,hn=0,sm=0;
    this.live(w).push((t,dt)=>{const u=(t+44)%58;for(const[q,red]of sig)q.visible=red===(u<18||u>53);g.visible=u<18;if(!g.visible){hn=0;return}const x=112-u*14.5;g.position.x=x;g.position.y=H+.02+Math.sin(t*17)*.006;P.x=clamp(x+18,-60,60);if(!dt||G.state!=='play')return;
      if(!hn&&u>2.5){hn=1;for(const[a,l]of[[0,.9],[1.1,1.3]])for(const q of[311,370,466])Snd.tone({f:q,fe:q*.985,len:l,v:.16,w:'sawtooth',a:.08,at:a,far:1},P)}
      if(t>ck){ck=t+.33;this.sWheels(P)}if(t>sm&&Math.abs(x)<80&&S.set.q){sm=t+.28;FX.puff(V3(x+1.1,H+3.4,Z),.4,2.6,1.9,0x3d3a39,false,1.4)}})},
  // تفاصيل السفينة: جسر قيادة بنوافذ، نوافذ دائرية، درابزين، رادار دوّار
  shipDetail(w){const M=w.m,W=0xeee6d6,D=this.INK,S=this.STEEL,z=-38.5;this.sign(M,'ship',[-6,4.4,z+.07],15,1.67);for(let i=0;i<9;i++){const x=22+i*2.3;M.limb([x,3.4,z-.02],[x,3.4,z+.08],.34,.34,S,'steel',16).limb([x,3.4,z+.08],[x,3.4,z+.09],.25,.25,0x1c2a30,'glass',14)}
    this.rail(M,[[-35,7,z-.1],[28.6,7,z-.1]],1.1,0xe8dcc0,2.4);for(let k=0;k<4;k++){M.box(28.95,7.4+k*2.6,-51.8,29.02,8.5+k*2.6,-40.2,'glass',0x1c2a30,0);M.box(29.6,7.4+k*2.6,-39.52,38.4,8.5+k*2.6,-39.45,'glass',0x1c2a30,0);for(let i=0;i<6;i++){M.cb(29.6+i*1.76,7.95+k*2.6,-39.46,.35,1.3,.12,W,'paint');M.cb(28.98,7.95+k*2.6,-51.8+i*2.32,.12,1.3,.5,W,'paint')}M.cb(34,9.1+k*2.6,-39.2,10.4,.12,.7,W,'paint');this.rail(M,[[28.9,9.1+k*2.6,-38.9],[39,9.1+k*2.6,-38.9]],.9,W,2)}
    for(const x of[26,24]){M.ball(x,8.6,-40.4,1.6,.55,.6,0xe0702a,'paint',18);M.cb(x,8.7,-40.4,3.1,.14,1.24,W,'paint')}M.limb([33,17,-46],[33,23,-46],.16,.1,W,'paint',10);M.limb([33,21.6,-47.4],[33,21.6,-44.6],.05,.05,W,'paint',6);
    const r=new Mesher();r.cb(0,0,0,.3,.34,2.6,W,'paint').cb(0,-.3,0,.3,.3,.3,D,'paint');const g=r.build(false);g.position.set(33,23.3,-46);w.group.add(g);this.live(w).push(t=>{g.rotation.y=t*1.6})},
  // ——— طلقة طاقة بطيئة يمكن تفاديها ———
  bolts:[],
  wipe(){for(const b of this.bolts)G.scene.remove(b.o);this.bolts=[];for(const g of this.rings)G.scene.remove(g.o);this.rings=[]},
  bolt(a,m,at){const y=a.yaw,s=a.scale||1,p=at?at.p:V3(a.pos.x+(Math.cos(y)*.28-Math.sin(y)*.7)*s,a.pos.y+1.28*s,a.pos.z+(-Math.sin(y)*.28-Math.cos(y)*.7)*s),d=V3(m.pos.x,m.pos.y+(m.prone?.3:m.crouch?.75:1.15),m.pos.z).sub(p).normalize();if(at&&at.a)d.applyAxisAngle(V3(0,1,0),at.a);
    if(!this.bg){this.bg=new THREE.SphereGeometry(.11,10,8);this.bg.scale(1,1,2.6);this.bm=new THREE.MeshBasicMaterial({color:lin(0x7fe9ff)})}const o=new THREE.Mesh(this.bg,this.bm);o.position.copy(p);o.lookAt(p.x+d.x,p.y+d.y,p.z+d.z);G.scene.add(o);this.bolts.push({o,d,a,l:2.2,n:0});FX.puff(p,.15,.7,.14,0x8feaff,true);Snd.tone({f:1300,fe:240,len:.24,v:.7,w:'sawtooth'},a.pos);Snd.burst({type:'bandpass',f:1800,q:1.2,len:.16,v:1.4},a.pos)},
  step(dt){for(let i=this.bolts.length-1;i>=0;i--){const b=this.bolts[i],p=b.o.position,q=p.clone().addScaledVector(b.d,dt*15),m=G.me;let end=G.state!=='play'||(b.l-=dt)<=0;
      if(!end&&!G.map.clear(p,q)){end=true;FX.part(p,8,0x8feaff,2.4,1);FX.puff(p,.2,.9,.18,0x8feaff,true)}
      if(!end&&m&&m.alive){const h=m.prone?.55:m.crouch?1.15:1.75;if(Math.hypot(q.x-m.pos.x,q.z-m.pos.z)<.42&&q.y>m.pos.y&&q.y<m.pos.y+h){end=true;damage(m,b.a.mdmg*(b.a.boss?.5:.9),b.a,{w:'طلقة طاقة'})}}
      if(end){G.scene.remove(b.o);this.bolts.splice(i,1);continue}p.copy(q);if(G.time>b.n){b.n=G.time+.05;FX.puff(p,.22,.05,.2,0x4fc4ff,true)}}},
  // اختيار نوع الآلة بحسب الموجة
  spec(w,k){if(w%5===0&&k===0)return this.bossSpec(w);const el=w%3===0&&k<Math.ceil(w/3),r=Math.random();return this.kindSpec(el?1:w>=2&&r<.28?2:w>=3&&r>.8?3:1,el,w)},
  // t النوع، وel ثقيل، وw القوة
  kindSpec(t,el,w){const D=S.diff*.2+.7,hp=55+w*13,v=rnd(2.9,3.7)+w*.11;
    return Object.assign({team:1,gunId:'shazya',look:{bot:t,heavy:el?1:0,cloth:el?0x8b918a:t===2?0xa88a3c:t===3?0x5f7f8a:pick([0x8a9684,0x9c9478,0x7d8b95]),vest:0,gear:el?0xa8402a:t===2?0x3a3f40:t===3?0xd2cdbd:0xb9b293,scarf:0}},
      el?{name:'هيكل ثقيل',max:hp*3.2,scale:1.35,speed:v*.8,mdmg:(13+w*1.2)*1.6*D}:t===2?{name:'عدّاء',max:hp*.55,scale:.88,speed:Math.min(6,v+1.9),mdmg:(13+w*1.2)*.65*D}:t===3?{name:'قاذف',max:hp*.9,scale:0,speed:v*.9,mdmg:(13+w*1.2)*D}:{name:'هيكل',max:hp,scale:0,speed:v,mdmg:(13+w*1.2)*D})},
  // دخان وشرر من الآلة المتضررة
  hurt(a){const q=a.ai;if(a.hp>a.max*.45||G.time<(q.smk||0))return;q.smk=G.time+rnd(.22,.5);const p=V3(a.pos.x+rnd(-.12,.12),a.pos.y+1.35*(a.scale||1),a.pos.z+rnd(-.12,.12));if(p.distanceTo(G.cam.position)>32)return;FX.puff(p,.12,.75,.9,0x2b2a29,false,.9);if(Math.random()<.5){FX.part(p,4,0xffc46a,1.4,.8);Snd.burst({type:'bandpass',f:3800,q:3,len:.05,v:.18},a.pos)}},
  foot(a){Neon.splash(a.pos,a.look.bot===4||a.look.heavy);if(a.look.bot===4)return this.sStep(a.pos);const h=a.look.heavy;Snd.burst({f:h?420:900,len:h?.2:.09,v:h?1.5:.6},a.pos);Snd.tone({f:h?120:a.look.bot===2?420:240,fe:h?70:a.look.bot===2?560:320,len:.09,v:h?.22:.07,w:'square'},a.pos)}
});
Object.assign(Mach,{
  sWheels(P){Snd.burst({type:'bandpass',f:620,q:.8,len:.13,v:.9,far:1},P);Snd.burst({type:'bandpass',f:520,q:.8,len:.13,v:.7,at:.11,far:1},P);Snd.burst({f:260,fe:.6,len:.42,v:.55,far:1},P)},
  sEngine(e){Snd.tone({f:52,fe:44,len:.36,v:.4,w:'sawtooth',a:.08},e);Snd.tone({f:104,fe:90,len:.3,v:.14,w:'square',a:.06},e)},
  sBeep(P){Snd.tone({f:1250,len:.2,v:.045,w:'square',far:1},P)},
  sClank(P){Snd.burst({f:700,len:.6,v:.7,far:1},P);Snd.tone({f:180,fe:95,len:.5,v:.1,w:'square',far:1},P)},
  sStep(P){Snd.burst({f:340,len:.3,v:1.6},P);Snd.tone({f:78,fe:38,len:.28,v:.7},P)},
  sStomp(P){Snd.burst({f:800,len:.9,v:1.2,fe:.08},P);Snd.tone({f:84,fe:26,len:.7,v:.9},P)},
  sCharge(P){Snd.tone({f:160,fe:900,len:.75,v:.4,w:'sawtooth',a:.5},P);Snd.tone({f:163,fe:1210,len:.75,v:.2,w:'square',a:.5},P)},
  sJet(P){Snd.burst({type:'bandpass',f:1500,fe:.7,q:.6,len:.32,v:.5},P)},
  // بقعة ضوء متدرجة على الأرض
  pool(){return new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,polygonOffset:true,polygonOffsetFactor:-3,vertexShader:'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;void main(){float k=max(0.,1.-dot(u,u));gl_FragColor=vec4(vec3(1.,.85,.6)*.2*k*k,1.);}'})},
  // ——— الصهريج: ثقب يقذف لهبًا، ثم انفجار ———
  hitWorld(p,n,by,dmg){const T=G.map&&G.map.tanks;if(!T||!by)return;for(const t of T){if(Math.abs(p.x-t.x)>4.6||Math.abs(p.z-t.z)>1.35||p.y<.75||p.y>3.2)continue;if(G.time<t.cool)return;t.hp+=dmg*(by.me?1:.35);t.by=by;
      if(t.hp>70*(t.jets.length+1)&&t.jets.length<3)t.jets.push({p:p.clone(),n:n.clone(),end:G.time+6,k:0,by});
      if(t.hp>320){t.hp=0;t.jets=[];t.cool=G.time+40;t.smoke=G.time+22;const c=V3(t.x,2.2,t.z);FX.boom(V3(t.x-2,1.4,t.z));explode(V3(p.x+n.x*.5,1.6,p.z+n.z*.5),7.5,150,by,'الصهريج');G.shake=Math.min(1,(G.shake||0)+.25)}return}},
  tanks(t,dt){const T=G.map.tanks;if(!T||!dt||G.state!=='play')return;for(const k of T){if(t<(k.smoke||0)&&t>(k.sm||0)){k.sm=t+.22;FX.puff(V3(k.x+rnd(-1.6,1.6),3.1,k.z),.6,3,2.2,0x1f1d1c,false,1.5)}if(!k.jets.length&&k.hp>0)k.hp=Math.max(0,k.hp-dt*12);
      for(let i=k.jets.length-1;i>=0;i--){const j=k.jets[i];if(t>j.end){k.jets.splice(i,1);continue}if(t<j.k)continue;j.k=t+.07;const s=Math.min(1,(j.end-t)/1.2);for(let q=0;q<2;q++){const d=rnd(.2,2.3)*s;FX.puff(V3(j.p.x+j.n.x*d,j.p.y+j.n.y*d+d*d*.09,j.p.z+j.n.z*d),.14+d*.16,.35+d*.42,.2,d<1?0xffd890:0xff7a2a,true,1)}if(Math.random()<.3)this.sJet(j.p);
        for(const a of G.actors)if(a.alive){const c=chestOf(a),x=c.x-j.p.x,y=c.y-j.p.y,z=c.z-j.p.z,d=x*j.n.x+y*j.n.y+z*j.n.z;if(d>0&&d<2.6&&Math.hypot(x-j.n.x*d,y-j.n.y*d,z-j.n.z*d)<.8)damage(a,3.2,j.by,{w:'لهب الصهريج'})}}}},
  // ——— «الجبّار»: آلة بأربع أرجل تظهر كل خمس موجات. المقاسات بمقياس 1/1.5 ———
  walker(o){const A=o.cloth,G1=o.gear,V=0x24292b,S=0x8d9394,E=0xff5a1f,P='paint',K='gun',b=new Mesher(),h=new Mesher(),R=[b,h];
    // البدن: صفائح متراكبة حول قلب مضيء
    b.cb(0,0,.05,.86,.4,1.16,V,K).cb(0,.24,.1,.78,.12,.98,A,P).cb(0,.33,.22,.5,.1,.6,A,P);for(const s of[-1,1]){b.cb(s*.42,.06,.05,.12,.36,.94,A,P,0,s*.22).cb(s*.3,.3,-.36,.24,.08,.3,G1,P,-.2,-s*.12).cb(s*.47,.02,.1,.03,.05,.6,E,'glow');for(let i=0;i<4;i++)b.cb(s*.5,.14,-.18+i*.18,.03,.14,.05,S,K,0,s*.22)}
    b.cb(0,.02,-.56,.62,.34,.12,A,P,.3).cb(0,-.2,-.42,.5,.14,.3,A,P,-.35).limb([0,.02,-.6],[0,.02,-.7],.17,.15,V,K,24).limb([0,.02,-.69],[0,.02,-.705],.125,.125,E,'glow',22);for(let i=0;i<6;i++){const a=i*1.047;b.limb([Math.cos(a)*.15,.02+Math.sin(a)*.15,-.66],[Math.cos(a)*.15,.02+Math.sin(a)*.15,-.72],.022,.018,S,K,8)}
    // ظهر: مشعّات وعوادم وقاذفا قنابل
    for(let i=0;i<7;i++)b.cb(0,.12,.66+i*.0,.0+.6,.02,.03,V,K).cb(0,-.1+i*.055,.65,.56,.022,.07,S,K);for(const s of[-1,1]){b.limb([s*.2,.3,.52],[s*.26,.62,.62],.055,.045,V,K,14).limb([s*.26,.62,.62],[s*.261,.625,.622],.034,.034,E,'glow',12).cb(s*.3,.44,.16,.2,.18,.34,G1,P,.16);for(const x of[-.045,.045])for(const y of[-.035,.045])b.limb([s*.3+x,.44+y,-.01],[s*.3+x,.44+y,-.04],.032,.032,0x0b0c0d,K,10);b.ball(s*.4,-.06,-.36,.13,.13,.13,V,K,16).ball(s*.4,-.06,.44,.13,.13,.13,V,K,16)}
    let q=[.12,.36,.4];for(let i=1;i<=6;i++){const e=[.12+i*.03,.36+Math.sin(i*.5)*.07,.4-i*.09];b.limb(q,e,.016,.016,0x7a2a1c,K,6);q=e}
    // البرج: عدسات ومدفعان
    h.limb([0,-.06,0],[0,.02,0],.17,.17,S,K,20).cb(0,.13,-.03,.34,.2,.42,V,K).cb(0,.24,.0,.36,.06,.4,A,P,-.08).cb(0,.13,-.25,.26,.055,.03,E,'glow');for(const s of[-1,1]){h.cb(s*.2,.14,-.02,.06,.22,.36,A,P,0,-s*.1).limb([s*.24,.1,0],[s*.3,.1,0],.08,.08,S,K,14).cb(s*.33,.1,-.06,.1,.13,.34,G1,P).limb([s*.33,.1,-.2],[s*.33,.1,-.62],.036,.032,V,K,14).limb([s*.33,.1,-.6],[s*.33,.1,-.68],.05,.05,S,K,14).limb([s*.33,.1,-.68],[s*.33,.1,-.684],.03,.03,0x7fe9ff,'glow',12)}h.limb([.1,.26,.14],[.14,.6,.2],.008,.003,V,K,5);
    // أربع أرجل: فخذ صاعد وساق هابطة بمكابس
    for(const z of[-1,1])for(const s of[-1,1]){const u=new Mesher(),l=new Mesher();u.limb([-.1,0,0],[.1,0,0],.1,.1,S,K,18).limb([0,0,0],[0,.02,-.5],.075,.06,V,K,14).cb(0,.07,-.27,.17,.1,.42,A,P,.03).cb(s*.09,.0,-.25,.04,.14,.34,G1,P).limb([-s*.07,-.03,-.06],[-s*.07,-.05,-.4],.02,.02,S,K,8).limb([-.09,.02,-.5],[.09,.02,-.5],.075,.075,S,K,16);
      l.limb([0,0,0],[0,-.98,0],.062,.045,V,K,14).cb(0,-.42,-.06,.16,.6,.08,A,P,.04).cb(0,-.05,-.09,.15,.18,.05,G1,P,.1).limb([-s*.06,-.06,.07],[-s*.05,-.7,.05],.018,.018,S,K,8).limb([0,-.94,0],[0,-1.03,0],.07,.11,S,K,16);for(let i=0;i<3;i++){const a=i*2.094-Math.PI/2;l.limb([Math.cos(a)*.06,-1.0,Math.sin(a)*.06],[Math.cos(a)*.21,-1.08,Math.sin(a)*.21],.034,.014,V,K,8)}R.push(u,l)}
    return this.rig(R)},
  buildWalker(o){const G2=()=>new THREE.Group(),root=G2(),torso=G2(),head=G2(),W=[];torso.position.y=1.05;head.position.set(0,.36,-.2);root.add(torso);torso.add(head);
    for(const z of[-1,1])for(const s of[-1,1]){const u=G2(),l=G2();u.position.set(s*.44,-.06,z<0?-.36:.44);u.rotation.order='YXZ';l.position.set(0,.02,-.5);u.add(l);torso.add(u);W.push([u,l,s,z])}
    const bones=[torso,head,...W.flatMap(w=>[w[0],w[1]])],skel=new THREE.Skeleton(bones,bones.map(()=>new THREE.Matrix4()));for(const[g,m]of bodyParts(o)){const q=new THREE.SkinnedMesh(g,m);q.bind(skel,new THREE.Matrix4());q.frustumCulled=false;root.add(q)}
    const m={root,hips:torso,torso,head,legs:[],arms:[],walk:W,skel,kind:4,muzzle:null,ph:rnd(6),low:0};this.poseWalker(m,0,.016);return m},
  poseWalker(m,spd,dt){m.ph+=dt*(1.2+spd*2.1)*(spd>.15?1:0);const t=performance.now()/1000,a=Math.min(1,spd/1.8),low=m.low=lerp(m.low,m.crouch||0,Math.min(1,dt*7)),dn=m.dead||0;
    m.torso.position.y=1.05-low*.34-dn*.72+Math.sin(m.ph*2)*.025*a+Math.sin(t*1.4)*.008;m.torso.rotation.set(Math.sin(m.ph)*.02*a-dn*.16,0,Math.sin(m.ph)*.03*a+dn*.24);
    // حل هندسي: القدم على الأرض، والفخذ والساق يلتقيان عند الركبة
    m.walk.forEach(([u,l,s,z],i)=>{const p=m.ph+(i===0||i===3?0:Math.PI),st=Math.sin(p)*.3*a,up=Math.max(0,Math.cos(p))*.2*a,fx=.44+low*.12+dn*.4,fz=z*(.42+dn*.25)-st,yaw=Math.atan2(-s*fx,-fz),r=Math.hypot(fx,fz),y=-(m.torso.position.y-.06)+1.08*.0+up+.06,L1=.5,L2=1.04,d=Math.min(1.5,Math.hypot(r,y)),e=Math.atan2(y,r),c=Math.acos(clamp((L1*L1+d*d-L2*L2)/(2*L1*d),-1,1)),k=Math.acos(clamp((L1*L1+L2*L2-d*d)/(2*L1*L2),-1,1));
      u.rotation.y=yaw;u.rotation.x=e+c;l.rotation.x=k-Math.PI/2})},
  bossSpec(w){const n=w/5,D=S.diff*.2+.7;return{team:1,gunId:'shazya',boss:true,name:'الجبّار',look:{bot:4,heavy:1,cloth:0x7f867c,gear:0xa8402a,vest:0,scarf:0},scale:1.5,max:this.BOSS_HP*(1+(n-1)*.7),speed:1.9,mdmg:(22+w*1.4)*D}},
  BOSS_HP:3000,
  // إصابة الزعيم: القلب الأمامي نقطة ضعف، ثم البدن والأرجل
  rayBoss(o,d,a,max){const c=Math.cos(a.yaw),s=Math.sin(a.yaw),y=a.pos.y+a.m.torso.position.y*1.5;let r=null;const S1=(x,yy,z,R,head)=>{const X=a.pos.x+x*c+z*s,Z=a.pos.z-x*s+z*c,ox=o.x-X,oy=o.y-yy,oz=o.z-Z,b=ox*d.x+oy*d.y+oz*d.z,q=b*b-(ox*ox+oy*oy+oz*oz-R*R);if(q<=0)return;const t=-b-Math.sqrt(q);if(t>0&&t<max&&(!r||t<r.t))r={t,head}};
    S1(0,y+.03,-.9,.3,true);S1(0,y,-.3,.62,false);S1(0,y,.45,.66,false);S1(0,y+.75,-.35,.36,false);for(const x of[-1,1])for(const z of[-1,1])for(let i=0;i<4;i++)S1(x*(.95+i*.06),a.pos.y+.2+i*.4,z*.92,.19,false);return r},
  gunPos(a,s){const m=a.m;m.root.updateMatrixWorld(true);return m.head.localToWorld(V3(s*.33,.1,-.7))},
  // سلوك الزعيم: رشقات، قنابل قوسية، ودهسة أرضية تُتفادى بالقفز. يعيد سرعة الحركة
  boss(a,dt,d,vis){const q=a.ai,m=G.me,T=G.time;if(!q.on){q.on=1;q.vol=T+2.5;q.lob=T+7;q.st=T+3}
    const dx=m.pos.x-a.pos.x,dz=m.pos.z-a.pos.z;a.m.head.rotation.y=clamp(angDiff(Math.atan2(-dx,-dz),a.yaw),-1,1);a.m.crouch=q.wind>0?1:0;
    if(q.wind>0){q.wind-=dt;if(q.wind<=0){const p=V3(a.pos.x,a.pos.y+.1,a.pos.z);this.sStomp(p);this.ring(p,5.2);G.shake=Math.min(1,(G.shake||0)+Math.max(0,.8-d*.05));Pad.buzz(1,.6,300);for(let i=0;i<10;i++){const k=i*.628;FX.puff(V3(p.x+Math.cos(k)*1.6,.2,p.z+Math.sin(k)*1.6),.5,2.2,.8,0xb8a58c,false,.5)}q.hitT=T+.02;q.hit=false}return 0}
    if(d<4.6&&T>q.st){q.st=T+3.4;q.wind=.75;this.sCharge(a.pos);return 0}
    if(q.shots>0){if(T>q.sn){q.sn=T+.17;q.shots--;const s=q.shots%2?1:-1,p=this.gunPos(a,s);if(G.map.clear(V3(a.pos.x,p.y,a.pos.z),p))this.bolt(a,m,{p,a:(q.shots%3-1)*.05})}return 0}
    if(vis&&d<42&&T>q.vol){if(!q.ch){q.ch=T+.75;this.sCharge(a.pos)}else if(T>q.ch){q.ch=0;q.vol=T+rnd(3,4.2);q.shots=a.hp<a.max*.4?9:6;q.sn=T}else if(Math.random()<.5)for(const s of[-1,1])FX.puff(this.gunPos(a,s),.35,.08,.16,0x7fe9ff,true);return 0}
    if(d>6&&d<34&&T>q.lob){q.lob=T+rnd(6,8.5);for(const s of[-1,1])later(s>0?.25:0,()=>{if(!a.alive||G.state!=='play')return;const f=Math.min(15,d*.62+1);throwNade(a,V3(dx/d+s*.08,.55,dz/d+s*.08).normalize(),f)})}
    return vis&&d<9&&d>5?0:a.speed*(a.hp<a.max*.4?1.35:1)},
  // حلقة الصدمة: تصيب من يقف على الأرض حين تبلغه
  rings:[],
  ringM:()=>new THREE.MeshBasicMaterial({color:lin(0xffb060),transparent:true,opacity:.8,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide}),
  ring(p,R){if(!this.rg)this.rg=new THREE.RingGeometry(.86,1,48);const o=new THREE.Mesh(this.rg,this.ringM());o.rotation.x=-Math.PI/2;o.position.copy(p);G.scene.add(o);this.rings.push({o,p,R,r:1,hit:false})},
  stepRings(dt){for(let i=this.rings.length-1;i>=0;i--){const g=this.rings[i],m=G.me,r0=g.r;g.r+=dt*9;g.o.scale.setScalar(g.r);g.o.material.opacity=.8*Math.max(0,1-g.r/g.R);if(m&&m.alive&&!g.hit&&G.state==='play'){const d=Math.hypot(m.pos.x-g.p.x,m.pos.z-g.p.z);if(d<=g.r&&d>=r0-.6&&d<g.R){g.hit=true;if(m.pos.y<g.p.y+.35){const b=G.actors.find(a=>a.boss);damage(m,(b?b.mdmg:25)*1.3,b&&b.alive?b:null,{w:'دهسة'})}}}if(g.r>=g.R||G.state==='lobby'){G.scene.remove(g.o);g.o.material.dispose();this.rings.splice(i,1)}}},
  // سقوط الزعيم: انفجارات متتابعة ثم إمداد
  bossDown(a,by){const p=a.pos.clone();for(let i=0;i<5;i++)later(.12+i*.28,()=>FX.boom(V3(p.x+rnd(-1.2,1.2),p.y+rnd(.4,2.2),p.z+rnd(-1.2,1.2))));G.boss=null;const m=G.me;if(m&&m.alive){m.score+=500;m.hp=m.max;for(const g of m.slots)if(g)g.res=g.st.res;m.nades=Math.max(m.nades,4);UI.medal('سقط الجبّار',500);UI.toast('سقط الجبّار: صحة كاملة وذخيرة وقنابل')}Pad.buzz(1,1,600)},
  bossDead(a,t){a.m.dead=Math.min(1,t/1.1);this.poseWalker(a.m,0,.016);if(t<3&&t>(a.sm||0)){a.sm=t+.12;FX.puff(V3(a.pos.x+rnd(-.8,.8),a.pos.y+1,a.pos.z+rnd(-.8,.8)),.5,2.4,1.6,0x242221,false,1.3)}},
  bossBar(){const e=$('boss'),b=G.boss;if(!e)return;const on=!!(b&&b.alive&&G.state==='play');if(e.hidden===on)e.hidden=!on;if(on)e.lastElementChild.firstElementChild.style.width=Math.max(0,b.hp/b.max*100)+'%'}
});
