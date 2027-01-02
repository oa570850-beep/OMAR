'use strict';
// الخرائط، التصادم، شبكة الملاحة للخصوم، السماء والبحر
const THEMES = {
  sunset:{h:17.5,az:168,top:0x2b5a6b,hor:0xf4a26b,low:0xe8794f,sun:0xffc98a,sunI:2.6,amb:0x9fc0cc,gnd:0x7a5a48,ambI:.65,fog:0xe0a07c,fd:[45,230],dir:[-.72,.42,-.42],sea:0x1f5d66},
  day:   {h:13,az:37,top:0x3b86a8,hor:0xf3e2bd,low:0xe6cfa0,sun:0xfff0cf,sunI:2.7,amb:0xc4dde6,gnd:0x9c8058,ambI:.95,fog:0xecd9b2,fd:[40,200],dir:[.5,.75,.38],sea:0x2f8a92},
  ash:   {h:9.4,az:132,top:0x54737c,hor:0xdcd6c4,low:0xb9b5a4,sun:0xfff1d8,sunI:2.1,amb:0xbdd0d2,gnd:0x6c6a55,ambI:1.0,fog:0xc4c6b8,fd:[50,240],dir:[-.45,.62,.5],sea:0x3a6d73},
  dawn:  {h:8,az:40,top:0x4c86a3,hor:0xffdcb4,low:0xf3b893,sun:0xffe2b8,sunI:2.5,amb:0xc3d6e4,gnd:0x96705a,ambI:.95,fog:0xf0c9a6,fd:[50,260],dir:[.62,.5,.52],sea:0x2f8a92},
  dust:  {h:13,az:37,top:0xa88a62,hor:0xdcb888,low:0xcaa070,sun:0xffdfae,sunI:1.7,amb:0xd8c2a0,gnd:0x8a6a48,ambI:1.05,fog:0xcfa87a,fd:[8,62],dir:[.5,.75,.38],sea:0x2f8a92,dust:1},
  dusk:  {h:17,az:156,top:0x2a3358,hor:0xf07a4a,low:0xb8483a,sun:0xffa868,sunI:2.3,amb:0x9a92b8,gnd:0x6a4438,ambI:.95,fog:0xb8685a,fd:[45,240],dir:[-.8,.27,.35],sea:0x2f5a72},
  mist:  {h:8.8,az:132,top:0x8fa6ac,hor:0xd8dcd6,low:0xc2c8c2,sun:0xfff0dc,sunI:1.5,amb:0xc8d4d4,gnd:0x70705c,ambI:1.1,fog:0xc4ccc8,fd:[14,120],dir:[-.45,.5,.5],sea:0x4a7478},
  storm: {h:21,az:129,top:0x0c1418,hor:0x30474e,low:0x1c2c32,sun:0xb8d2dc,sunI:1.05,amb:0x6c98a4,gnd:0x2c3c42,ambI:1.15,fog:0x22363c,fd:[14,85],dir:[.4,.7,-.5],sea:0x0b2026,night:1,wet:1,rain:1,bolt:1,neon:[0x3fd9ff,0xff7a36,0x4dffb8,0xff3b3b]},
  rainy: {h:7.1,az:210,top:0x0f2433,hor:0x7a5a4e,low:0x4a3c40,sun:0xffc79a,sunI:.95,amb:0x7fa3b4,gnd:0x33383c,ambI:.95,fog:0x2f3b45,fd:[20,130],dir:[-.72,.42,-.42],sea:0x123038,night:1,wet:1,rain:1,neon:[0xff7a36,0x3fd9ff,0xffb23e,0xff4fa0]},
  nightS:{h:21,az:129,top:0x120e22,hor:0x4a3052,low:0x2c1f38,sun:0xb9b4e6,sunI:.95,amb:0x7a78a8,gnd:0x2c2632,ambI:.85,fog:0x2a2036,fd:[18,95],dir:[.4,.7,-.5],sea:0x0c2a30,night:1,wet:1,rain:1,neon:[0xff4fa0,0xffb23e,0x3fd9ff,0xb18cff]},
  nightT:{h:21,az:129,top:0x0a1426,hor:0x2f4668,low:0x1c2b44,sun:0xa9c4e6,sunI:1.0,amb:0x6a8cb0,gnd:0x28303c,ambI:.85,fog:0x1a2a42,fd:[18,105],dir:[.4,.7,-.5],sea:0x0c2a30,night:1,wet:1,rain:1,neon:[0x3fd9ff,0xff4fa0,0xffb23e,0x7dff9c]},
  night: {h:21,az:129,top:0x08161c,hor:0x2c5a5e,low:0x173338,sun:0xa9d6dc,sunI:1.15,amb:0x5f98a3,gnd:0x23343a,ambI:.85,fog:0x173a40,fd:[18,95],dir:[.4,.7,-.5],sea:0x0c2a30,night:1,wet:1,rain:1,neon:[0x3fd9ff,0xffb23e,0x4dffb8,0xff5a4a]}};
const CC=[0x9c4030,0x2d5f6b,0xb58a42,0x4d6350,0x8b8f8c,0x965235,0x37506a];
class World{
  constructor(id){
    this.id=id; this.boxes=[]; this.m=new Mesher(); this.group=new THREE.Group(); this.points=[]; this.loot=[]; this.tops=[]; this.neons=[]; this.occ=[]; this.farB=[]; this.fm=new Mesher(); this.seed=7;
    const[nm,sk]=id.split('@'),base=nm.replace('N',''), th=this.theme=Object.assign({},THEMES[sk||(nm.endsWith('N')?{souk:'nightS',station:'nightT'}[base]||'night':{harbor:'sunset',souk:'day',station:'dawn',island:'ash'}[base])]); Day.init(this,th);
    this[base](); this.sky(th); this.makeGrid(); this.dress(); const g=this.m.build(true); this.group.add(g); const fg=this.fm.build(true); fg.traverse(o=>{o.castShadow=false}); this.group.add(fg); this.m=this.fm=null; Nature.world(this); Yard.world(this); Day.bake(this); this.makeMap();
  }
  r(){this.seed=(this.seed*16807)%2147483647;return this.seed/2147483647}
  // صندوق: مركز x,z وقاعدة y
  B(x,y,z,w,h,d,mat,hex,o={}){
    const b={x0:x-w/2,x1:x+w/2,y0:y,y1:y+h,z0:z-d/2,z1:z+d/2};
    // مبانٍ خارج ساحة اللعب: ظلها مخبوز فلا تدخل خريطة الظل المتحركة
    const fr=this.X&&!o.ghost&&y<1&&h>4&&(b.x1<-this.X-1.2||b.x0>this.X+1.2||b.z1<-this.Z-1.2||b.z0>this.Z+1.2);if(fr)this.farB.push(b);else if(!o.ghost&&mat!=='glow'&&mat!=='room'&&(w>.6)+(h>.6)+(d>.6)>1&&y<14)this.occ.push(b);
    if(!o.ghost) (fr?this.fm:this.m).box(b.x0,b.y0,b.z0,b.x1,b.y1,b.z1,mat,hex,o.ao===undefined?y<.3&&h>.6:o.ao);
    if(!o.ghost&&y+h>.5&&Math.min(w,d)>.4)this.tops.push([b.x0,b.x1,b.y0,b.y1,b.z0,b.z1]);if(!o.no){b.mat=mat;this.boxes.push(b)} return b;
  }
  // لوح زجاج خلفه غرفة (1) أو محل (2) أو باب حديد مغلق (3)؛ يرسم الـ shader ما بداخله
  pane(x,y,z,w,h,ax,s,kind){this.B(x,y,z,ax?.08:w,h,ax?w:.08,'room',0,{no:1,ao:0});const c=this.m.b.room.c,n=c.length;for(let i=n-108;i<n;i+=3){c[i]=w/8;c[i+1]=h/8;c[i+2]=(kind+(ax?8:0))/16}}
  // لافتة نيون: الجهة n s e w، ورقم الاسم في اللوحة
  neon(x,y,z,dir,k,w,on=1){const f=this.f||1,D={n:[0,-1],s:[0,1],e:[1,0],w:[-1,0]}[dir],n=[D[0]*f,D[1]*f],ry=Math.atan2(n[0],n[1]),g=new THREE.PlaneGeometry(w,w/4),u=g.attributes.uv,X=(k%2)*.5,Y=1-((k>>1)+1)/8;x*=f;z*=f;for(let i=0;i<4;i++)u.setXY(i,X+u.getX(i)*.5,Y+u.getY(i)/8);
    this.B(x,y-w/8-.05,z,n[0]?.1:w+.1,w/4+.1,n[0]?w+.1:.1,'plain',0x14181b,{no:1,ao:0});this.m.geo(g,new THREE.Matrix4().makeRotationY(ry).setPosition(x+n[0]*.06,y,z+n[1]*.06),'neon',on?0xffffff:0x3a3a3a);
    this.neons.push({p:[x+n[0]*.1,y,z+n[1]*.1],n,w,on,c:lin(new THREE.Color(Neon.NAMES[k][1]).getHex())})}
  // حبل لمبات متدلٍّ بين نقطتين
  bulbs(a,b,sag=.7){const f=this.f||1,L=Math.hypot(b[0]-a[0],b[2]-a[2]),n=Math.max(4,Math.round(L/.75)),C=[0xffc46a,0xffc46a,0xff8a5a,0xffe0a0,0x8fe6ff],P=i=>{const t=i/n;return[lerp(a[0],b[0],t)*f,lerp(a[1],b[1],t)-Math.sin(t*3.1416)*sag,lerp(a[2],b[2],t)*f]};for(let i=0;i<n;i++){this.m.limb(P(i),P(i+1),.011,.011,0x15181a,'plain',4);if(i){const p=P(i);this.m.ball(p[0],p[1]-.075,p[2],.05,.065,.05,C[i%5],'glow',6)}}}
  // تناظر دوراني 180° لعدالة الخريطة
  sym(fn){this.f=1;fn();this.f=-1;fn();this.f=1}
  P(x,y,z,w,h,d,mat,hex,o){const f=this.f||1;return this.B(x*f,y,z*f,w,h,d,mat,hex,o)}
  cont(x,z,ax,lv=0,hex=CC[0],open){
    const f=this.f||1; x*=f; z*=f; const L=6.1,W=2.5,H=2.6,y=lv*H, w=ax?W:L, d=ax?L:W;
    if(open){ const t=.09; this.B(x,y,z,w,.08,d,'wood',0x7a6048); this.B(x,y+H-.1,z,w,.1,d,'metal',hex);
      if(ax){this.B(x-w/2+t/2,y,z,t,H,d,'metal',hex);this.B(x+w/2-t/2,y,z,t,H,d,'metal',hex)}
      else{this.B(x,y,z-d/2+t/2,w,H,t,'metal',hex);this.B(x,y,z+d/2-t/2,w,H,t,'metal',hex)}
    }else{
      this.B(x,y,z,w,H,d,'metal',hex);
      for(const s of[-1,1]) for(const q of[-.7,-.25,.25,.7]) ax?this.B(x+q*1.2,y+.15,z+s*(d/2+.02),.05,H-.3,.05,'plain',0xb9bdb8,{no:1}):this.B(x+s*(w/2+.02),y+.15,z+q*1.2,.05,H-.3,.05,'plain',0xb9bdb8,{no:1});
    }
    for(const a of[0,H-.12]) for(const s of[-1,1]) ax?this.B(x+s*w/2,y+a,z,.1,.12,d+.06,'plain',0x3b3f3d,{no:1}):this.B(x,y+a,z+s*d/2,w+.06,.12,.1,'plain',0x3b3f3d,{no:1});
  }
  crate(x,z,s=1.2,lv=0,hex=0xd8b98a){this.P(x,lv,z,s,s,s,'crate',hex)}
  barrel(x,z,hex=0xc4472b){x*=this.f||1;z*=this.f||1;this.m.geo(new THREE.CylinderGeometry(.32,.32,.95,14),new THREE.Matrix4().makeTranslation(x,.475,z),'plain',hex);
    for(const y of[.3,.65])this.m.geo(new THREE.CylinderGeometry(.34,.34,.04,14),new THREE.Matrix4().makeTranslation(x,y,z),'plain',0x2a2a28);this.B(x,0,z,.58,.95,.58,'plain',0,{ghost:1})}
  // جدار محوري بفتحات [{t:موضع, w:عرض, a:أسفل, b:أعلى}]
  wall(x0,z0,x1,z1,h,th,mat,hex,ops=[],y=0){
    const ax=Math.abs(x1-x0)<.01, a=ax?Math.min(z0,z1):Math.min(x0,x1), L=ax?Math.abs(z1-z0):Math.abs(x1-x0);
    const seg=(s,e,y0,y1)=>{if(e-s<.02||y1-y0<.02)return;const c=a+(s+e)/2;ax?this.B(x0,y+y0,c,th,y1-y0,e-s,mat,hex):this.B(c,y+y0,z0,e-s,y1-y0,th,mat,hex)};
    let p=0; for(const o of ops.slice().sort((q,w)=>q.t-w.t)){const s=o.t-o.w/2,e=o.t+o.w/2;seg(p,s,0,h);seg(s,e,0,o.a||0);seg(s,e,o.b||2.4,h);
      if(o.a){const c=a+o.t,t=.08;ax?this.B(x0,y+o.a-t,c,th+.16,t,o.w+.2,'plain',0x6b4a33,{no:1}):this.B(c,y+o.a-t,z0,o.w+.2,t,th+.16,'plain',0x6b4a33,{no:1})} p=e}
    seg(p,L,0,h);
  }
  // بيت يمكن دخوله: أبواب ونوافذ على الجهات n s e w
  house(x,z,w,d,h,doors,mat,hex,roof=0x8a7a66){
    const t=.3,f=this.f||1; x*=f;z*=f; if(f<0) doors=doors.replace(/./g,c=>({n:'s',s:'n',e:'w',w:'e'})[c]);
    const op=(k,L)=>{const o=[]; if(doors.includes(k)) o.push({t:L/2,w:1.7,b:2.4}); for(const q of[.2,.8]) if(L>6.5||!doors.includes(k)) o.push({t:L*q,w:1.3,a:1.05,b:2.2}); return o};
    this.wall(x-w/2,z-d/2+t/2,x+w/2,z-d/2+t/2,h,t,mat,hex,op('n',w)); this.wall(x-w/2,z+d/2-t/2,x+w/2,z+d/2-t/2,h,t,mat,hex,op('s',w));
    this.wall(x-w/2+t/2,z-d/2+t,x-w/2+t/2,z+d/2-t,h,t,mat,hex,op('w',d-2*t)); this.wall(x+w/2-t/2,z-d/2+t,x+w/2-t/2,z+d/2-t,h,t,mat,hex,op('e',d-2*t));
    this.B(x,h,z,w+.5,.25,d+.5,'concrete',roof); for(const s of[-1,1]){this.B(x+s*(w/2+.1),h+.25,z,.25,.5,d+.5,mat,hex);this.B(x,h+.25,z+s*(d/2+.1),w+.5,.5,.25,mat,hex)}
    this.B(x,0,z,w-.5,.02,d-.5,'wood',0xa98d6c,{no:1});
  }
  block(x,z,w,d,h,hex,trim=0x6b4a33){ // مبنى مصمت بتفاصيل
    this.P(x,0,z,w,h,d,'plaster',hex); const f=this.f; x*=f;z*=f;const shops=/souk|station/.test(this.id),HS=(a,b)=>{const v=Math.sin(a*12.9+b*78.2)*43758.5;return v-Math.floor(v)}; this.B(x,h,z,w+.3,.3,d+.3,'plaster',hex);
    for(const s of[-1,1]){
      for(let i=1;i<w/2.6;i++) for(let y=1.3;y<h-1.4;y+=2.6){const X=x-w/2+i*2.6-.1; if(X>x+w/2-.8)continue;if(shops&&y<2&&Math.abs(z+s*(d/2+1.5))<this.Z){if(X>x+w/2-1.15||X<x-w/2+1.15)continue;const v=HS(X*f,z*f+s*f),k=Math.floor(HS(z*f,X*f+s)*8),on=v>.24;this.pane(X,.3,z+s*(d/2+.02),2.2,2.15,0,s,on?2:3);const q=this.f;this.f=1;this.neon(X,2.9,z+s*(d/2+.1),s>0?'s':'n',k,2.3,on);this.f=q;continue}this.pane(X,y,z+s*(d/2+.02),.95,1.25,0,s,1);this.B(X,y-.12,z+s*(d/2+.06),1.2,.12,.2,'plain',trim,{no:1});this.B(X,y+1.25,z+s*(d/2+.05),1.2,.12,.14,'plain',trim,{no:1})}
      for(let i=1;i<d/2.6;i++) for(let y=1.3;y<h-1.4;y+=2.6){const Z=z-d/2+i*2.6-.1; if(Z>z+d/2-.8)continue;if(shops&&y<2&&Math.abs(x+s*(w/2+1.5))<this.X){if(Z>z+d/2-1.15||Z<z-d/2+1.15)continue;const v=HS(Z*f,x*f+s*f),k=Math.floor(HS(x*f,Z*f+s)*8),on=v>.24;this.pane(x+s*(w/2+.02),.3,Z,2.2,2.15,1,s,on?2:3);const q=this.f;this.f=1;this.neon(x+s*(w/2+.1),2.9,Z,s>0?'e':'w',k,2.3,on);this.f=q;continue}this.pane(x+s*(w/2+.02),y,Z,.95,1.25,1,s,1);this.B(x+s*(w/2+.06),y-.12,Z,.2,.12,1.2,'plain',trim,{no:1})}
    }
  }
  stairs(x,z,dx,dz,w,h){const n=Math.ceil(h/.4),f=this.f||1;for(let i=0;i<n;i++){const q=i*.42;this.B((x+dx*q)*f,0,(z+dz*q)*f,dx?.44:w,(i+1)*h/n,dz?.44:w,'concrete',0xb8b2a6)}}
  // جرف صخري بأخاديد عمودية وطبقات أفقية
  static rock(a,b,h,s){const g=new THREE.CylinderGeometry(a,b,h,40,7),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),r=Math.hypot(x,z);if(r<.01)continue;const t=Math.atan2(z,x),k=1+.09*Math.sin(t*5+s)+.06*Math.sin(t*11+s*2+y*.3)+.04*Math.sin(t*17+s)+.035*Math.sin(y*2.1+s+Math.sin(t*3));p.setXYZ(i,x*k,y,z*k)}g.computeVertexNormals();const u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*8,u.getY(i)*2);return g}
  palm(x,z,h=6){
    x*=this.f||1;z*=this.f||1; let p=[x,0,z]; const lean=this.r()*.8-.4;
    for(let i=0;i<6;i++){const q=[x+lean*((i+1)/6)**2*1.4,h*(i+1)/6,z];this.m.limb(p,q,.2-.015*i,.17-.015*i,i%2?0x8d7253:0x846a4c,'grass',9);p=q}
    for(let i=0;i<13;i++){const a=i/13*6.28+this.r()*.4,c=Math.cos(a),s=Math.sin(a);let k=p;for(let j=1;j<=4;j++){const u=j/4,q=[p[0]+c*2.6*u,p[1]+.55*Math.sin(u*2.4)-u*u*1.5,p[2]+s*2.6*u];
      this.m.limb(k,q,.035*(1.2-u),.035*(1.1-u),0x7d7a45,'plain',4);
      // وريقات رفيعة متدلية على جانبي السعفة
      const V=[],N=[],hx=u<.3?0x6d7a3e:i%3?0x4f6a34:0x5f7a3c;for(let t=0;t<4;t++){const e=(t+.5)/4,uu=u-.25+e*.25,o=[0,1,2].map(w=>lerp(k[w],q[w],e)),l=.85*Math.sin(Math.min(1,uu*1.15+.18)*3.0)+.12;for(const g of[-1,1]){const d=[c*.55-s*g*.8,-.55-.3*uu,s*.55+c*g*.8],w=.045,b1=[o[0]-c*w,o[1],o[2]-s*w],b2=[o[0]+c*w,o[1],o[2]+s*w],tp=[o[0]+d[0]*l,o[1]+d[1]*l,o[2]+d[2]*l];for(const f of[[b1,b2,tp],[b2,b1,tp]]){for(const v of f){V.push(...v);N.push(-s*g*.3,.9,c*g*.3)}}}}
      const lg=new THREE.BufferGeometry();lg.setAttribute('position',new THREE.Float32BufferAttribute(V,3));lg.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));lg.setAttribute('uv',new THREE.Float32BufferAttribute(V.flatMap((v,i)=>i%3?[]:(i/3)%3===(((i/9)|0)%2?2:2)?[.1,1]:[.9,0]),2));this.m.geo(lg,null,'leaf',hx);k=q}}
    this.B(x,0,z,.4,3,.4,'plain',0,{ghost:1});
  }
  lamp(x,z){x*=this.f||1;z*=this.f||1;this.B(x,0,z,.14,4.6,.14,'plain',0x2b3235);this.B(x,4.6,z,.9,.1,.3,'plain',0x2b3235,{no:1});this.B(x,4.55,z,.6,.05,.2,'glow',0xffe2a8,{no:1,ao:0});(this.lamps=this.lamps||[]).push([x,4.4,z])}
  border(X,Z,h,mat,hex){this.B(0,0,-Z-.5,2*X+2,h,1,mat,hex);this.B(0,0,Z+.5,2*X+2,h,1,mat,hex);this.B(-X-.5,0,0,1,h,2*Z,mat,hex);this.B(X+.5,0,0,1,h,2*Z,mat,hex);this.X=X;this.Z=Z}
  // ——— الخريطة 1: المرفأ ———
  harbor(){
    const X=34,Z=23; this.border(X,Z,1.1,'concrete',0xb8aca0); // حاجز منخفض يكشف البحر
    for(const s of[-1,1]){this.B(0,1.1,s*(Z+.5),2*X+2,9,1,'plain',0,{ghost:1});this.B(s*(X+.5),1.1,0,1,9,2*Z,'plain',0,{ghost:1})}
    this.m.box(-X-14,-3,-Z-15,X+14,0,Z+15,'asphalt',0x857d74,0);this.lane=Yard.lane(X+9.8,Z+12.6,6.5);
    for(let i=-4;i<=4;i++){this.B(i*7.6,.005,-15.4,3.6,.012,.18,'plain',0xe8d9b0,{no:1,ao:0});this.B(i*7.6,.005,15.4,3.6,.012,.18,'plain',0xe8d9b0,{no:1,ao:0})}
    // المستودع المركزي
    const wh=0xd8c4a4; for(const s of[-1,1]){this.wall(-9,s*7,9,s*7,5,.35,'brick',wh,[{t:s>0?5:13,w:2.8,b:3},{t:s>0?12.5:5.5,w:2.4,a:1.1,b:2.3}]);this.wall(s*9,-6.8,s*9,6.8,5,.35,'brick',wh,[{t:6.8,w:4,b:3.4}])}
    for(const s of[-1,1]) this.B(0,5,s*5.1,18.8,.25,4.3,'metal',0x6f7f80); for(let i=-2;i<=2;i++) this.B(i*4,4.7,0,.3,.35,14,'plain',0x4a3a33,{no:1}); 
    this.sym(()=>{this.P(-5.6,0,-5.2,5.8,2.2,2.4,'concrete',0xb5aa9a);this.stairs(-.6,-5.2,-1,0,2.2,2.2);this.crate(4.6,-3.6);this.crate(5.9,-3.5);this.crate(5.2,-3.6,1,1.2);this.crate(-3.2,1.9,1.1);this.barrel(7.6,-5.7);this.barrel(7.6,-4.9,0x1f6f78);this.P(-6.5,4,-1.6,.2,1,.2,'plain',0x333333,{no:1})});
    this.P(0,0,0,2.4,1.05,1.2,'crate',0xc7ab7d);
    // الحاويات
    this.sym(()=>{const c=(x,z,a,l,h,o)=>this.cont(x,z,a,l,CC[h],o);
      c(-14,-12,0,0,0);c(-14,-12,0,1,2);c(-20.5,-12,0,0,1);c(-5,-13,1,0,3,1);c(1.8,-18.5,0,0,5);c(8.2,-18.5,0,0,1);c(8.2,-18.5,0,1,0);c(8,-11.4,0,0,2,1);c(16.5,-14.4,1,0,6);c(16.5,-20.2,1,0,4);
      c(-17,-3.2,1,0,5);c(-14.2,3.9,1,0,3,1);c(-22.5,3,0,0,2);c(-22.5,3,0,1,6);c(23,-8.2,0,0,0);
      this.crate(-10.9,-9.4);this.crate(-10.8,-10.7,1);this.crate(12.6,-9.6);this.crate(-24.3,-7.2,1.3);this.crate(-25.6,-7.2,1);this.barrel(-9.6,-17.6);this.barrel(-9,-18.2,0xd9a441);this.barrel(12.4,-17);this.crate(-3,-20.8,1.3);this.crate(20.4,-17.5);
      this.P(-13.2,0,-18.3,3.6,1,.5,'concrete',0xcfc6b8);this.P(11.8,0,0,.5,1.05,3.4,'concrete',0xcfc6b8);this.P(-27.5,0,-1.5,.6,1.1,4,'concrete',0xcfc6b8);this.P(26.5,0,-14,3.4,1.1,.6,'concrete',0xcfc6b8);
      this.neon(3.2,4.05,7.24,'s',8,3);this.neon(9.24,4.2,0,'e',9,3.2);this.neon(-14,3.95,-10.66,'s',10,3.2);this.neon(8.2,3.95,-17.16,'s',1,3.2);this.neon(-22.5,3.95,4.34,'s',11,2.8);this.neon(-20.5,1.7,-10.66,'s',15,2.4);this.bulbs([-9,5.1,-7],[-14,5.35,-10.8],.8);this.bulbs([9.1,5.1,-7],[16.4,2.8,-11.3],.4);this.bulbs([-9,4.95,7.3],[9,4.95,7.3],.25);
      this.lamp(-29,-10);this.lamp(-9.8,-14.8);this.lamp(20,-11);
      this.crane(-24,-28.2)});
    this.ship(); Mach.shipDetail(this); this.lighthouse(-74,-62); this.points=[[-22,-15],[0,2.4],[22,15]]; this.lobby=[-29.2,0,17.6,.62];
  }
  cont2(x,y,z){this.B(x,y,z,6.1,2.6,2.5,'metal',CC[1],{no:1})}
  ship(){const o={no:1},z=-46;this.B(4,-3,z,78,9,15,'metal',0x2f3d42,o);this.B(4,-3,z+7.55,78,3.4,.1,'plain',0xa23a24,o);this.B(4,6,z+7.3,78,1,.3,'plain',0xe8dcc0,o);this.B(34,6,z,10,12,13,'plaster',0xeee6d6,o);this.B(34,15.4,z,11,1.6,15,'plain',0x2b3a3c,o);for(let r=0;r<3;r++)for(let i=0;i<6;i++){this.pane(30.3+i*1.5,7.4+r*2.6,z+6.52,.95,1.1,0,1,1);this.pane(28.98,7.4+r*2.6,z-4.5+i*1.8,.95,1.1,1,-1,1)}this.B(37,18,z,3,5,3,'plain',0xc4472b,o);
    for(let i=0;i<8;i++)for(let j=0;j<4;j++)for(let k=0;k<(i<2?1:1+(i*7+j*5)%4);k++)this.B(-28+i*6.6,6+k*2.6,z-4.8+j*3.1,6.1,2.55,2.6,'metal',CC[(i*3+j*5+k*2)%7],o)}
  lighthouse(x,z){const M=this.m;this.B(x,-3,z,16,5,16,'concrete',0x7a6e62,{no:1});for(let i=0;i<6;i++)M.geo(new THREE.CylinderGeometry(3-.3*(i+1),3-.3*i,5,18),new THREE.Matrix4().makeTranslation(x,4.5+i*5,z),'plain',i%2?0xc4472b:0xf0e6d2);M.geo(new THREE.CylinderGeometry(1.2,1.2,3,12),new THREE.Matrix4().makeTranslation(x,33.5,z),'glow',0xfff0c0);M.geo(new THREE.ConeGeometry(2,2,14),new THREE.Matrix4().makeTranslation(x,36,z),'plain',0x2b3235)}
  // ——— الخريطة 2: السوق القديم ———
  souk(){
    const X=30,Z=26; this.border(X,Z,6,'plaster',0xd9b98a); this.m.box(-X-30,-1,-Z-30,X+30,0,Z+30,'sand',0xd6bd92,0);
    const A=0xe0c194,B2=0xd1a878,C=0xe8d3ae;
    const M=this.m; for(let i=0;i<3;i++)M.geo(new THREE.CylinderGeometry(3.4-i*1.25,3.4-i*1.25,.55+i*.75,24),new THREE.Matrix4().makeTranslation(0,(.55+i*.75)/2,0),'concrete',i===0?0xcdbb9c:0xe3d6bd);
    M.geo(new THREE.CylinderGeometry(3.05,3.05,.03,24),new THREE.Matrix4().makeTranslation(0,.565,0),'plain',0x2f8a92); this.B(0,0,0,6,.55,6,'plain',0,{ghost:1}); this.B(0,0,0,2,2.05,2,'plain',0,{ghost:1});
    this.sym(()=>{
      this.house(-13,-9,8,7,3.6,'se','plaster',C);this.block(-13,-19.5,9,7,6.6,A);this.block(-23.5,-12,5.5,9,5.4,B2);this.house(-2,-18.5,7.5,7,3.4,'sw','plaster',A);this.block(7.8,-15.2,6,8.5,7.4,C);this.block(18.5,-19,8,7,5,A);
      this.house(17,-8,8,6.6,3.6,'wn','plaster',B2);this.block(-21.5,1.2,7,6,6.2,C);this.block(26.6,-7,3.8,10,6.6,A);
      const stall=(x,z,c,ax)=>{this.P(x,0,z,ax?1.1:2.8,.95,ax?2.8:1.1,'wood',0xb58a5a);for(const a of[-1.35,1.35])for(const b of[-.8,.8])this.P(x+(ax?b:a),0,z+(ax?a:b),.1,2.5,.1,'plain',0x6b4a33,{no:1});for(let i=0;i<6;i++)this.P(x+(ax?0:-1.4+.56*i),2.5,z+(ax?-1.4+.56*i:0),ax?2.2:.56,.06,ax?.56:2.2,'plain',i%2?0xf0e3c8:c,{no:1});for(let i=0;i<4;i++){const q=-1+i*.65;this.m.ball((x+(ax?0:q))*this.f,1.02,(z+(ax?q:0))*this.f,.24,.18,.24,[0xc4472b,0xd9a441,0x5c7d45,0xb35a2a][i],'plain',8)}};
      stall(-6.4,-7.2,0xc4472b,1);stall(4.8,-7.6,0x1f6f78,0);stall(10.4,-3.4,0xd9a441,1);stall(-9,-1.5,0xb35a2a,1);stall(-16.6,-14.3,0x1f6f78,0);
      this.crate(-13.6,-4.6);this.crate(-14.9,-4.6,1);this.crate(2.9,-13.2,1.1);this.crate(12.5,-12.6);this.crate(22.4,-14.6,1.3);this.crate(-26,-6.4);this.barrel(-7.6,-12.4,0xb35a2a);this.barrel(-7.6,-13.2,0xb35a2a);this.barrel(13.6,-3.5,0x1f6f78);this.barrel(-17.3,.4,0xb35a2a);
      this.P(-26.5,0,6.2,3,1,.6,'plaster',A);this.P(15,0,-2.2,3,1.05,.6,'plaster',C);
      this.palm(-5,-4.6,6.4);this.palm(5.6,-4.2,5.6);this.palm(-28,-20,7);this.palm(24,-2.6,6);this.lamp(-9.4,-4.6);this.lamp(12.6,-8.6);
      this.neon(-13,3.02,-5.44,'s',1,2.6);this.neon(-2,2.92,-14.94,'s',4,2.4);this.neon(12.94,3.02,-8,'w',7,2.2);
      this.bulbs([-9,3.8,-5.6],[4.8,5,-11.2],.9);this.bulbs([-8.6,4.6,-16.4],[4.8,5.2,-14],.9);this.bulbs([13,3.8,-10.6],[10.8,5.4,-13],.3);this.bulbs([-9,3.8,-12.4],[-18,4.6,.6],1);this.bulbs([-9,3.85,-5.6],[9.2,4.5,12.4],1);
      for(const x of[-9.5,3.4]) for(let i=0;i<7;i++) this.P(x-2.4+i*.8,3.9-Math.sin(i/6*3.14)*.4,-12.9,.5,.5,.03,'plain',[0xc4472b,0xf0e3c8,0x1f6f78,0xd9a441][i%4],{no:1});
    });
    for(let i=0;i<26;i++){const a=i/26*6.283,R=46+this.r()*16,h=5+this.r()*9,w=8+this.r()*7,d=8+this.r()*7,x=Math.cos(a)*R,z=Math.sin(a)*R,ax=Math.abs(x)>Math.abs(z);this.B(x,0,z,w,h,d,'plaster',[A,B2,C][i%3],{no:1});for(let y=6.4;y<h-1.3;y+=2.6)for(let q=-(ax?d:w)/2+1.4;q<(ax?d:w)/2-1;q+=2.5)ax?this.pane(x-Math.sign(x)*(w/2+.02),y,z+q,1,1.3,1,1,1):this.pane(x+q,y,z-Math.sign(z)*(d/2+.02),1,1.3,0,1,1)}
    this.points=[[-24,-3.6],[0,5],[24,3.6]]; 
  }
  // ——— الخريطة 4: محطة القطار ———
  station(){
    const X=36,Z=22,o={no:1},M=this.m,A=0xdcae84,B2=0xc98e68;this.border(X,Z,4.2,'brick',0xd0a486);M.box(-210,-1,-210,210,0,210,'sand',0xcfa37e,0);
    M.box(-X,0,-5.2,X,.012,5.2,'asphalt',0x9a8470,0);
    this.sym(()=>{
      // السكة والقطار
      Mach.track(this,X,3);
      this.car(-20,3,'loco',0xa03c26);this.car(-8.4,3,'box',0x3f666a);this.car(8.2,3,'flat');this.car(20.2,3,'tank',0xcfc6b0);
      // الرصيف والمظلة
      this.P(0,0,8,42,.4,4,'concrete',0xd8c8b2);this.P(0,.4,6.15,42,.012,.22,'plain',0xe0a83c,{no:1,ao:0});
      for(let i=-2;i<=2;i++){this.P(i*8,.4,8.6,.3,3.5,.3,'plain',0x2c5a5e);this.P(i*8,3.6,8,.16,.18,4.6,'plain',0x2c5a5e,o)}
      for(let i=0;i<19;i++)this.P(-18+i*2,3.88,8,2,.1,4.8,'plain',i%2?0xf0e3c8:0x2f7d84,o);
      for(const x of[-12,4]){this.P(x,.4,9.3,2.4,.5,.6,'wood',0xb58a5a);this.P(x,.9,9.55,2.4,.5,.1,'wood',0xb58a5a)}
      this.P(12,.4,7.2,1.5,1,.8,'wood',0x8a5a3a);this.P(12,1.4,7.2,1.1,.4,.6,'plain',0xc4472b);this.P(-4,.4,7.4,1.2,.8,.9,'crate',0xcaa06c);
      // مبنى المحطة وبرج الساعة
      this.house(-3,15.6,15,6.6,3.8,'nsew','plaster',A,0xb0604a);this.crate(-7,17.2);this.P(.6,0,15.6,3.4,1.05,.7,'wood',0x8a5a3a);
      this.P(9,0,16.4,3.4,9,3.4,'brick',B2);this.P(9,9,16.4,4,.4,4,'concrete',0xf0e3c8,o);M.geo(new THREE.ConeGeometry(2.7,2.6,4),new THREE.Matrix4().makeRotationY(Math.PI/4).setPosition(9*this.f,10.7,16.4*this.f),'plain',0x2f7d84);
      for(const s of[-1,1]){M.limb([9*this.f,7.4,(16.4+s*1.7)*this.f],[9*this.f,7.4,(16.4+s*1.8)*this.f],1.15,1.15,0xf6eedb,'plain',24);this.P(9,7.4,16.4+s*1.84,.09,.85,.05,'plain',0x1c2a2c,o);this.P(9.28,7.36,16.4+s*1.84,.6,.09,.05,'plain',0x1c2a2c,o)}
      // الأطراف: خزان ماء ومخازن وعتاد
      this.block(20.5,17.5,8,6,5,B2,0x2f7d84);this.cont(28.5,11,1,0,CC[2],1);this.cont(-17,17.6,0,0,CC[4]);this.cont(-28.6,9.4,0,0,CC[1]);
      const w=[-29,17.4];for(const a of[-1.5,1.5])for(const b of[-1.5,1.5])this.P(w[0]+a,0,w[1]+b,.3,5,.3,'plain',0x4a3a33);const f=this.f;M.geo(new THREE.CylinderGeometry(2.6,2.6,3,18),new THREE.Matrix4().makeTranslation(w[0]*f,6.5,w[1]*f),'wood',0xb07a52);M.geo(new THREE.ConeGeometry(2.9,1.4,18),new THREE.Matrix4().makeTranslation(w[0]*f,8.7,w[1]*f),'plain',0x7a3a2a);
      this.crate(-23.4,13.2,1.3);this.crate(-24.8,13.4,1);this.crate(25,7.4);this.crate(14.6,12.6,1.2);this.barrel(13.4,12.4,0x1f6f78);this.barrel(-12.4,12.2);this.barrel(-13.1,12.3,0xd9a441);this.barrel(31.8,3.8);this.P(-30.5,0,3.4,.6,1.1,4,'concrete',0xd8c8b2);this.P(29.6,0,17.5,3,1.1,.6,'concrete',0xd8c8b2);
      this.neon(-3,3.1,12.24,'n',12,3.6);this.neon(-14,3.5,5.52,'n',15,2.4);this.neon(13,3.5,5.52,'n',13,2.2);this.neon(9,5.2,14.64,'n',14,2.9);this.neon(4.56,3.1,15.6,'e',4,2.6);this.bulbs([-19,3.82,5.55],[-15.4,3.82,5.55],.12);this.bulbs([-12.4,3.82,5.55],[11.6,3.82,5.55],.2);this.bulbs([4.4,3.9,12.4],[16,4.5,11.4],.7);this.bulbs([-10.4,3.9,12.4],[-21.8,4.5,11],.8);
      this.lamp(-21.8,11);this.lamp(16,11.4);this.lamp(-33,6);this.palm(33.5,19.5,6.5);this.palm(-33.8,12,5.6);
    });
    Mach.viaduct(this,-41);
    // تلال صخرية في الأفق
    for(let i=0;i<18;i++){const a=i/18*6.283+this.r()*.2,R=88+this.r()*60,h=14+this.r()*24,w=10+this.r()*16;for(let k=0;k<3;k++)M.geo(World.rock(w*(.92-k*.12),w*(1.05-k*.12),h/3,i*7+k),new THREE.Matrix4().makeTranslation(Math.cos(a)*R,h/6+k*h/3,Math.sin(a)*R),'rock',[0xb5694a,0xc98260,0xa85c42][(k+i)%3])}
    this.points=[[-16,7.4],[0,0],[16,-7.4]];
  }
  // ——— الخريطة 3: الجزيرة ———
  island(){
    this.X=this.Z=92; const X=92,M=this.m; M.box(-X-3,-3,-X-3,X+3,0,X+3,'grass',0x8b9272,0);
    for(const s of[-1,1]){this.B(0,0,s*(X+.5),2*X,8,1,'plain',0,{ghost:1});this.B(s*(X+.5),0,0,1,8,2*X,'plain',0,{ghost:1})}
    const put=[],free=(x,z,r)=>{for(const p of put)if(Math.hypot(p[0]-x,p[1]-z)<p[2]+r)return false;put.push([x,z,r]);return true};
    for(const s of[0,1]) for(const k of[-30,30]) s?M.box(-X,0,k-2.4,X,.015,k+2.4,'asphalt',0x8b877c,0):M.box(k-2.4,0,-X,k+2.4,.02,X,'asphalt',0x8b877c,0);
    const towns=[[-55,-55],[0,-58],[56,-50],[-60,2],[0,0],[60,6],[-52,56],[4,58],[56,58]], cols=[0xd8c9ae,0xc9a37c,0xb9c2bb,0xcf9a78];
    towns.forEach(([tx,tz],i)=>{
      if(i===4||i===7){ // ساحة حاويات
        for(let a=0;a<14;a++){const x=tx+(this.r()-.5)*38,z=tz+(this.r()-.5)*36;if(!free(x,z,3.9))continue;const h=CC[a%7],ax=this.r()<.5?1:0,op=this.r()<.35;this.cont(x,z,ax,0,h,op);if(!op&&this.r()<.4)this.cont(x,z,ax,1,CC[(a+3)%7]);this.loot.push([x+(ax?2.4:0),z+(ax?0:2.4)])}
      }else for(let a=0;a<9;a++){const x=tx+(this.r()-.5)*42,z=tz+(this.r()-.5)*42;if(Math.abs(Math.abs(x)-30)<8.5||Math.abs(Math.abs(z)-30)<8.5||!free(x,z,7.4))continue;
        const w=8+this.r()*3,d=7+this.r()*3;this.house(x,z,w,d,3.3,['ns','ew','se','nw'][a%4],a%2?'plaster':'brick',cols[(a+i)%4]);this.loot.push([x-1.6,z],[x+1.8,z+1.2]);if(this.r()<.5)this.crate(x+w/2-1.2,z-d/2+1.2,1)}
    });
    for(let i=0;i<120;i++){const x=(this.r()-.5)*176,z=(this.r()-.5)*176,k=this.r();if(Math.abs(Math.abs(x)-30)<4||Math.abs(Math.abs(z)-30)<4||!free(x,z,2.2))continue;
      if(k<.45){const s=1+this.r()*1.3;M.geo(new THREE.DodecahedronGeometry(s,0),new THREE.Matrix4().compose(V3(x,s*.27,z),new THREE.Quaternion().setFromEuler(new THREE.Euler(k*9,k*5,0)),V3(1.1,.85,1)),'rock',[0x8d897c,0x7c7a70,0x9a9384][i%3]);this.B(x,0,z,s*1.6,s*1.1,s*1.5,'concrete',0,{ghost:1})}
      else if(k<.85) this.pine(x,z,5+this.r()*4); else{this.crate(x,z,1.3);this.crate(x+1.3,z+.2,1);this.loot.push([x,z+1.8])}}
    this.lighthouse(-118,-96);
  }
  // الشجرة تُرسم مكررة: حجم يتغير 15٪ على الأكثر ودوران ثابت البذرة
  pine(x,z,h){const k=Nature.h2(x,z,31);(this.trees=this.trees||[]).push([x,z,6.8*(.85+(h-5)/4*.3),k*6.283]);this.B(x,0,z,.45,3,.45,'plain',0,{ghost:1})}
  pineG(x,z,h){const M=this.m;M.limb([x,0,z],[x,h*.5,z],.2,.14,0x5e4632,'leaf',7);M.limb([x,h*.45,z],[x,h*.98,z],.13,.02,0x5e4632,'leaf',6);M.b.leaf.u=M.b.leaf.u.map((v,i)=>i%2?0:1);
    // أغصان إبرية متدلية على طبقات بدل المخاريط
    const V=[],N=[],cl=[];for(let l=0;l<13;l++){const e=l/12,y=h*(.24+e*.7),R=(1-e*.88)*h*.27,n=Math.round(12-e*6);for(let k=0;k<n;k++){const a=k/n*6.28+l*1.3+this.r()*.4,L=R*(.75+this.r()*.4),c=Math.cos(a),s=Math.sin(a),w=L*.34,dr=L*(.3+this.r()*.2),A=[x,y+.12,z],T2=[x+c*L,y-dr,z+s*L],mx=x+c*L*.5,mz=z+s*L*.5,my=y-dr*.25,B1=[mx-s*w,my-w*.5,mz+c*w],B2=[mx+s*w,my-w*.5,mz-c*w],K=[mx,my+.05,mz];for(const f of[[A,B1,K],[K,B1,T2],[A,K,B2],[K,T2,B2]])for(const g of[f,[f[0],f[2],f[1]]])for(const v of g){V.push(...v);N.push(c*.45,.8,s*.45)}}}
    const lg=new THREE.BufferGeometry();lg.setAttribute('position',new THREE.Float32BufferAttribute(V,3));lg.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));lg.setAttribute('uv',new THREE.Float32BufferAttribute(V.flatMap((v,i)=>{if(i%3)return[];const q=Math.hypot(V[i]-x,V[i+2]-z)/(h*.3);return[clamp(.95-q,.05,1),clamp(q,0,1)]}),2));M.geo(lg,null,'leaf',0x40562f)}
  // ——— السماء والإضاءة والبحر ———
  sky(t){
    const g=this.group, d=this.L.dir.clone(), u=h=>({value:lin(h)});
    // الهاتف: ضجيج الغيوم والجبال من صورة جاهزة بقراءة واحدة بدل أربع عمليات جيب
    const nt=I.touch;if(nt&&!World.nq){const N=256,q=new Uint8Array(N*N);let r=90210;for(let i=0;i<q.length;i++)q[i]=(r=r*16807%2147483647)/2147483647*256;const x=World.nq=new THREE.DataTexture(q,N,N,THREE.LuminanceFormat);x.wrapS=x.wrapT=THREE.RepeatWrapping;x.magFilter=x.minFilter=THREE.LinearFilter;x.unpackAlignment=1;x.needsUpdate=true}
    const sm=new THREE.ShaderMaterial({side:THREE.BackSide,defines:nt?{NT:1}:{},depthWrite:false,fog:false,uniforms:{a:u(t.top),b:u(t.hor),c:u(t.low),s:u(t.sun),d:{value:d},n:{value:0},e:{value:lin(0xff9a55)},t:{value:0},mk:{value:t.dust||t.rain?0:1},nq:{value:nt?World.nq:null}},
      vertexShader:'varying vec3 v;void main(){v=position;gl_Position=(projectionMatrix*modelViewMatrix*vec4(position,1.)).xyww;}',
      fragmentShader:`varying vec3 v;uniform vec3 a,b,c,s,d,e;uniform float n,t,mk;
      float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}
      #ifdef NT
      uniform sampler2D nq;float ns(vec2 p){vec2 i=floor(p),f=p-i;return texture2D(nq,(i+f*f*(3.-2.*f)+.5)/256.).r;}
      float n1(float x){return ns(vec2(x,5.));}
      #else
      float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
      float n1(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(h(vec2(i,5.)),h(vec2(i+1.,5.)),f);}
      #endif
      // قمم متكررة حول الأفق كله بلا فاصل
      float pk(float q,float k,float o){float x=(q/6.28319+.5)*k,w=smoothstep(.94,1.,x/k);return mix(n1(x+o),n1(x-k+o),w)*.6+mix(n1(x*3.+o),n1((x-k)*3.+o),w)*.28+mix(n1(x*9.+o),n1((x-k)*9.+o),w)*.12;}
      void main(){vec3 r=normalize(v);float y=max(r.y,0.);vec3 k=mix(b,a,pow(clamp(y*1.7,0.,1.),.62));k=mix(c,k,smoothstep(-.02,.12,r.y));
      float m=max(dot(r,d),0.);k+=s*(smoothstep(.99955,.99985,m)*mix(9.,2.2,n)+pow(m,700.)*1.6+pow(m,14.)*.22*(1.-n*.7));
      if(r.y>.02){vec2 u=r.xz/(r.y+.16)*1.5;float e1=smoothstep(.02,.22,r.y);
        vec2 z=u*.55+t*vec2(.0011,.0006);float hi=ns(z*vec2(1.,3.1))*.55+ns(z*vec2(3.3,7.))*.3+ns(z*9.)*.15;k=mix(k,mix(b,s,.5)*1.05,smoothstep(.5,.95,hi)*e1*.38*(1.-n*.8));
        vec2 p=u+t*vec2(.0042,.0017);float q=ns(p)*.5+ns(p*2.1+3.)*.26+ns(p*4.3)*.13+ns(p*8.7)*.07+ns(p*17.)*.04;vec2 dl=d.xz*.22;float q2=ns(p+dl)*.5+ns((p+dl)*2.1+3.)*.26+ns((p+dl)*4.3)*.13;
        float w=smoothstep(.47,.64,q)*e1,li=clamp(.62+(q*.9-q2)*2.6,0.,1.),th=smoothstep(.55,.85,q);k=mix(k,mix(mix(a,c,.45)*mix(.62,.44,th),mix(b,s,.6)*1.12,li*(1.-th*.35))*(1.-n*.8),w*.84);
      if(n>.2){vec2 z2=floor(r.xz/(r.y+.3)*140.);k+=step(.9965,h(z2))*.7*smoothstep(.1,.4,r.y)*n*(1.-w);}}
      // ثلاث سلاسل جبال: الأبعد أفتح وأبطأ انزياحًا مع حركة الكاميرا
      if(mk>.5&&r.y<.16)for(int i=0;i<3;i++){float f=float(i),R=1500.-f*430.;vec2 w=cameraPosition.xz/R+normalize(r.xz);float q=atan(w.y,w.x),H=.022+pk(q,17.+f*9.,f*37.)*(.105-f*.022)-f*.006;
        if(r.y<H){vec3 mc=mix(mix(b,a,.45)*.62,mix(a,vec3(.03,.04,.05),.5)*.6,f*.42);k=mix(k,mix(mc,mix(c,b,.5),.62-f*.2),smoothstep(0.,.0035,H-r.y)*(.94));}}
      if(n>.5&&mk<.5){float g=r.x/length(r.xz);k+=e*pow(max(g,0.),10.)*exp(-y*9.)*.5;float A=(atan(r.z,r.x)+3.1416)*24.,B=floor(A),H=.018+h(vec2(B,3.))*.055+h(vec2(floor(A*.31),7.))*.05,A2=A*1.9+.4,B2=floor(A2),H2=.012+h(vec2(B2,9.))*.045;vec3 bg=k;
        if(r.y<H)k=bg*.72+mix(b,a,.35)*.42;if(r.y<H2){k=bg*.55+mix(b,a,.6)*.4;}vec2 w=vec2(A*9.,r.y*330.),z=floor(w),f=fract(w);if(r.y<max(H,H2)-.004&&r.y>.004&&h(z+B*3.)>.8&&f.x>.25&&f.x<.75&&f.y>.3&&f.y<.75)k+=mix(e,vec3(.5,.75,1.),step(.8,h(z.yx)))*.55;}
      gl_FragColor=vec4(k,1.);
      #include <tonemapping_fragment>
      #include <encodings_fragment>
      }`});
    this.dome=new THREE.Mesh(new THREE.SphereGeometry(420,32,20),sm); this.dome.renderOrder=9;/* بعد المباني: لا تُلوَّن سماء محجوبة */ this.dome.frustumCulled=false; g.add(this.dome);
    const sun=this.sun=new THREE.DirectionalLight(0xffffff,1), R=Math.hypot(this.X,this.Z)+4; sun.position.copy(d).multiplyScalar(R+40); sun.castShadow=true; const c=sun.shadow.camera;
    c.left=c.bottom=-R; c.right=c.top=R; c.near=1; c.far=R*2+90; g.add(sun,sun.target);
    g.add(this.hemi=new THREE.HemisphereLight(0xffffff,0xffffff,1));
    if(!/souk|station/.test(this.id)){
      const N=Neon.U,s=this.sea=new THREE.Mesh(new THREE.PlaneGeometry(820,820),new THREE.ShaderMaterial({fog:false,transparent:true,uniforms:{nz:N.nz,rf:N.rf,rm:N.rm,rk:N.rk,sd:{value:null},hd:{value:0},px:{value:new THREE.Vector2(1,1)},cn:{value:new THREE.Vector2(.1,400)},t:{value:0},w:u(t.sea),h:u(t.hor),f:u(t.fog),s:u(t.sun),d:{value:d.clone()},fd:{value:0}},
        vertexShader:'varying vec3 p;varying float z;void main(){vec4 q=modelMatrix*vec4(position,1.);p=q.xyz;q=viewMatrix*q;z=-q.z;gl_Position=projectionMatrix*q;}',
        fragmentShader:`varying vec3 p;varying float z;uniform sampler2D nz,rf,sd;uniform mat4 rm;uniform float t,rk,hd,fd;uniform vec2 px,cn;uniform vec3 w,h,f,s,d;
        void main(){vec3 v=normalize(cameraPosition-p);float D=length(cameraPosition-p),a=1./(1.+D*.022+D*D*.0004);
        // خريطتا ميل تتحركان في اتجاهين، والناتج يُوحَّد قبل حساب اللمعان
        vec2 q=p.xz,n1=texture2D(nz,q*.052+t*vec2(.013,.007)).ba*2.-1.,n2=texture2D(nz,q.yx*.021+t*vec2(-.006,.0095)).ba*2.-1.,n3=texture2D(nz,q*.19+t*vec2(-.021,.03)).ba*2.-1.;vec2 m=(n1*.5+n2*.62+n3*.28)*a;vec3 n=normalize(vec3(m.x,1.,m.y));
        // عمق الماء: عمق المشهد الخطي من خريطة العمق ناقص عمق سطح الماء
        float dp=4.;if(hd>.5){float e=texture2D(sd,gl_FragCoord.xy*px).x*2.-1.;dp=(2.*cn.x*cn.y/(cn.y+cn.x-e*(cn.y-cn.x))-z)*D/max(z,.1)*max(v.y,.02);dp=dp<0.?4.:dp;}
        float fr=.02+.98*pow(1.-max(dot(n,v),0.),5.);fr=mix(fr,pow(1.-max(v.y,0.),4.)*.85,.5);vec3 sk=mix(h,f,.35);if(rk>.5){vec4 o=rm*vec4(p,1.);vec2 c=clamp(o.xy/o.w+m*.07,.002,.998);sk=mix(sk,min(texture2D(rf,c,1.).rgb,vec3(5.)),.85);}
        vec3 k=mix(w*mix(vec3(1.5,1.7,1.5),vec3(.72),1.-exp(-dp*.45)),sk,clamp(fr,0.,.9));k+=s*pow(max(dot(reflect(-d,n),v),0.),140.)*2.2;
        float al=1.-exp(-dp*1.25);if(hd>.5){float g=texture2D(nz,q*.17+t*vec2(.02,-.013)).r*.6+texture2D(nz,q*.045-t*.008).g*.55,e=.3*(.45+g);float fo=smoothstep(e,e*.35,dp)*smoothstep(.38,.62,g+.18*sin(t*.9+dp*16.))*smoothstep(70.,30.,D);k=mix(k,(h+f+s*.6)*.42,fo*.9);al=max(al,fo);}
        al=max(al,fr);k=mix(k,f,1.-exp(-fd*fd*D*D));gl_FragColor=vec4(k,mix(al,1.,smoothstep(60.,110.,D)));
        #include <tonemapping_fragment>
        #include <encodings_fragment>
        }`}));s.renderOrder=-.5;
      s.rotation.x=-Math.PI/2; s.position.y=-1.6; g.add(s);
    }
    this.fog=new THREE.FogExp2(0xffffff,1.5/t.fd[1]);
  }
  // ——— الاستعلامات ———
  ray(ox,oy,oz,dx,dy,dz,max=300){
    let best=max,hit=null,mt=''; const ix=1/(dx||1e-9),iy=1/(dy||1e-9),iz=1/(dz||1e-9);
    for(const b of this.boxes){
      const ax=(b.x0-ox)*ix,bx=(b.x1-ox)*ix,ay=(b.y0-oy)*iy,by=(b.y1-oy)*iy,az=(b.z0-oz)*iz,bz=(b.z1-oz)*iz;
      const nx=ax<bx?ax:bx,ny=ay<by?ay:by,nz=az<bz?az:bz, t0=Math.max(nx,ny,nz), t1=Math.min(ax>bx?ax:bx,ay>by?ay:by,az>bz?az:bz);
      if(t1>=Math.max(t0,0)&&t0<best&&t0>0){best=t0;mt=b.mat;hit=t0===nx?[-Math.sign(dx),0,0]:t0===ny?[0,-Math.sign(dy),0]:[0,0,-Math.sign(dz)]}
    }
    if(dy<0){const t=-oy/dy;if(t>0&&t<best){best=t;mt='';hit=[0,1,0]}}
    return {t:best,n:hit,m:mt};
  }
  clear(a,b){const dx=b.x-a.x,dy=b.y-a.y,dz=b.z-a.z,d=Math.hypot(dx,dy,dz);return d<.1||this.ray(a.x,a.y,a.z,dx/d,dy/d,dz/d,d-.05).n===null}
  floor(x,z,feet,r=.28,step=.55){let y=0;for(const b of this.boxes)if(b.y1>y&&b.y1<=feet+step&&x>b.x0-r&&x<b.x1+r&&z>b.z0-r&&z<b.z1+r)y=b.y1;return y}
  push(p,feet,h,r=.36){ // إزاحة أسطوانة خارج الصناديق
    for(let k=0;k<2;k++) for(const b of this.boxes){
      if(b.y1<=feet+.55||b.y0>=feet+h) continue; const cx=clamp(p.x,b.x0,b.x1),cz=clamp(p.z,b.z0,b.z1); let dx=p.x-cx,dz=p.z-cz; const d2=dx*dx+dz*dz; if(d2>=r*r) continue;
      if(d2>1e-8){const d=Math.sqrt(d2);p.x+=dx/d*(r-d);p.z+=dz/d*(r-d)}
      else{const a=[p.x-b.x0,b.x1-p.x,p.z-b.z0,b.z1-p.z],i=a.indexOf(Math.min(...a));if(i===0)p.x=b.x0-r;if(i===1)p.x=b.x1+r;if(i===2)p.z=b.z0-r;if(i===3)p.z=b.z1+r}
    }
  }
  // تفاصيل أرضية بلا تصادم: شقوق وبقع وبرك وحطام وأوراق
  dress(){
    const M=this.m,big=this.X>50,N=big?260:170,soft=/souk/.test(this.id)||big;let k=0;
    for(let i=0;i<N;i++){const c=this.cells[Math.floor(this.r()*this.cells.length)],p=this.pos(c),x=p.x+this.r()*.6-.3,z=p.z+this.r()*.6-.3,y=this.floor(x,z,0,0);if(y>.45)continue;const g=this.g,near=[[1,0],[-1,0],[0,1],[0,-1]].some(d=>!this.free(x+d[0],z+d[1])),a=this.r()*6.28,T=this.r();
      const put=(geo,mat,hex,yy,rx=0,rz=0,s=1)=>M.geo(geo,new THREE.Matrix4().compose(V3(x,y+yy,z),new THREE.Quaternion().setFromEuler(new THREE.Euler(rx,a,rz)),V3(s,s,s)),mat,hex);
      if(near&&T<.55){for(let j=0;j<4+this.r()*6;j++){const s=.04+this.r()*.12;M.geo(new THREE.DodecahedronGeometry(s,0),new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(j*2,j*3,j)).setPosition(x+(this.r()-.5)*1.1,y+s*.18,z+(this.r()-.5)*1.1),soft?'rock':'concrete',[0xb8ab98,0x9a8d7c,0x8a8178][j%3])}}
      else if(near&&T<.68&&!big){for(let j=0;j<5;j++)M.geo(new THREE.BoxGeometry(1.15,.022,.14),new THREE.Matrix4().makeRotationY(a).multiply(new THREE.Matrix4().makeTranslation(0,y+.12,(j-2)*.22)).premultiply(new THREE.Matrix4().makeTranslation(x,0,z)),'wood',0xa98d6c);for(const q of[-.5,0,.5])M.geo(new THREE.BoxGeometry(.09,.1,1.02),new THREE.Matrix4().makeRotationY(a).multiply(new THREE.Matrix4().makeTranslation(q,y+.055,0)).premultiply(new THREE.Matrix4().makeTranslation(x,0,z)),'wood',0x8f7352)}
      else if(near&&T<.8&&!big){put(new THREE.TorusGeometry(.26,.1,8,18),'rubber',0x1c1c1c,.1,Math.PI/2)}
      else if(T>.9)put(new THREE.PlaneGeometry(.21,.3).rotateX(-Math.PI/2),'plain',0xd8d2c2,.012+this.r()*.004);
      else if(big&&T>.35){for(let j=0;j<7;j++){const h=.14+this.r()*.24,b=j*.9;M.geo(new THREE.ConeGeometry(.02,h,3),new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(this.r()*.7-.35,b,this.r()*.7-.35)).setPosition(x+Math.cos(b)*.16,y+h/2-.02,z+Math.sin(b)*.16),'plain',[0x7b7f52,0x8d8a5c,0x666f45][j%3])}}
    }
    // طبقات ملصقة شفافة: شقوق، زيت، غبار، برك عاكسة
    const D=World.decals||(World.decals=World.makeDecals()),ge=[[],[],[],[]];
    for(let i=0;i<(big?150:120);i++){const p=this.pos(this.cells[Math.floor(this.r()*this.cells.length)]),y=this.floor(p.x,p.z,0,0),t=soft?(this.r()<.75?2:0):[0,0,1,2,3,3][Math.floor(this.r()*6)],s=[2.2,1.3,3.6,1.9][t]*(.6+this.r()*.8),a=this.r()*6.28;if(y>.45||y>0&&t!==0||t===3&&this.theme.wet)continue;const c=Math.cos(a)*s/2,q=Math.sin(a)*s/2;ge[t].push([p.x,y+.016+t*.003,p.z,c,q])}
    ge.forEach((l,t)=>{if(!l.length)return;const P=[],U=[],N=[];for(const[x,y,z,c,s]of l){const v=[[-c+s,-s-c],[-c-s,-s+c],[c-s,s+c],[c+s,s-c]],uv=[[0,0],[0,1],[1,1],[1,0]];for(const i of[0,1,2,0,2,3]){P.push(x+v[i][0],y,z+v[i][1]);U.push(...uv[i]);N.push(0,1,0)}}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setAttribute('normal',new THREE.Float32BufferAttribute(N,3));const m=new THREE.Mesh(g,D[t]);m.receiveShadow=true;m.renderOrder=1+t;this.group.add(m)});
  }
  static makeDecals(){
    const cv=f=>{const c=document.createElement('canvas');c.width=c.height=256;f(c.getContext('2d'));return Gfx.tex(c,true)},blob=(x,n,r,a,col)=>{for(let i=0;i<n;i++){const X=128+(Math.random()-.5)*r*1.6,Y=128+(Math.random()-.5)*r*1.6,R=r*(.3+Math.random()*.5),g=x.createRadialGradient(X,Y,0,X,Y,R);g.addColorStop(0,`rgba(${col},${a})`);g.addColorStop(.7,`rgba(${col},${a*.8})`);g.addColorStop(1,`rgba(${col},0)`);x.fillStyle=g;x.fillRect(0,0,256,256)}};
    const mk=(map,o)=>new THREE.MeshStandardMaterial(Object.assign({map,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,roughness:.95,envMapIntensity:.4},o));
    return[mk(cv(x=>{x.strokeStyle='rgba(22,18,14,.8)';const br=(X,Y,a,l,w)=>{x.lineWidth=w;x.beginPath();x.moveTo(X,Y);for(let i=0;i<l;i++){a+=(Math.random()-.5)*.9;X+=Math.cos(a)*9;Y+=Math.sin(a)*9;if(X<14||Y<14||X>242||Y>242)break;x.lineTo(X,Y);if(Math.random()<.16&&w>.8)br2.push([X,Y,a+(Math.random()<.5?1:-1),l*.5,w*.6])}x.stroke()},br2=[];for(let i=0;i<4;i++)br(128,128,i*1.6+Math.random(),14,2.4);while(br2.length)br(...br2.pop())})),
      mk(cv(x=>blob(x,7,60,.34,'16,14,12')),{roughness:.35}),mk(cv(x=>blob(x,10,72,.10,'70,54,36'))),mk(cv(x=>blob(x,9,62,.42,'26,27,27')),{roughness:.04,metalness:.1,envMapIntensity:1.5})];
  }
  makeGrid(){
    const cs=this.X>50?1:.75,nx=Math.ceil(this.X*2/cs),nz=Math.ceil(this.Z*2/cs),k=new Uint8Array(nx*nz),r=.42; this.g={cs,nx,nz,k};
    for(const b of this.boxes){ if(b.y1<.45||b.y0>1.75) continue;
      const i0=Math.max(0,Math.ceil((b.x0-r+this.X)/cs-.5)),i1=Math.min(nx-1,Math.floor((b.x1+r+this.X)/cs-.5)),j0=Math.max(0,Math.ceil((b.z0-r+this.Z)/cs-.5)),j1=Math.min(nz-1,Math.floor((b.z1+r+this.Z)/cs-.5));
      for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++)k[j*nx+i]=1}
    // إبقاء أكبر منطقة متصلة فقط
    const id=new Int32Array(nx*nz); let n=0,best=0,bn=0; for(let s=0;s<k.length;s++){if(k[s]||id[s])continue;n++;let c=0;const q=[s];id[s]=n;while(q.length){const a=q.pop();c++;const x=a%nx;for(const b of[x>0?a-1:-1,x<nx-1?a+1:-1,a-nx,a+nx])if(b>=0&&b<k.length&&!k[b]&&!id[b]){id[b]=n;q.push(b)}}if(c>bn){bn=c;best=n}}
    this.cells=[]; for(let s=0;s<k.length;s++){if(id[s]!==best)k[s]=1;else this.cells.push(s)}
    this.points=this.points.map(p=>this.near(p[0],p[1])); this.loot=this.loot.map(p=>this.near(p[0],p[1]));
  }
  cell(x,z){const g=this.g;return clamp(Math.floor((z+this.Z)/g.cs),0,g.nz-1)*g.nx+clamp(Math.floor((x+this.X)/g.cs),0,g.nx-1)}
  pos(c){const g=this.g;return {x:(c%g.nx+.5)*g.cs-this.X,z:(Math.floor(c/g.nx)+.5)*g.cs-this.Z}}
  free(x,z){return Math.abs(x)<this.X&&Math.abs(z)<this.Z&&!this.g.k[this.cell(x,z)]}
  near(x,z){if(this.free(x,z))return{x,z};let b=null,d=1e9;for(const c of this.cells){const p=this.pos(c),e=(p.x-x)**2+(p.z-z)**2;if(e<d){d=e;b=p}}return b}
  rand(){return this.pos(pick(this.cells))}
  path(a,b){ // خوارزمية A*
    const g=this.g,{nx,nz,k}=g; a=this.near(a.x,a.z);b=this.near(b.x,b.z); const s=this.cell(a.x,a.z),e=this.cell(b.x,b.z); if(s===e) return [b];
    if(!g.G){g.G=new Float32Array(nx*nz);g.V=new Uint32Array(nx*nz);g.F=new Int32Array(nx*nz);g.D=new Uint32Array(nx*nz);g.id=0} const id=++g.id,ex=e%nx,ez=e/nx|0;
    const H=[],hp=(c,f)=>{let i=H.length;H.push([f,c]);while(i){const p=(i-1)>>1;if(H[p][0]<=H[i][0])break;[H[p],H[i]]=[H[i],H[p]];i=p}},
      po=()=>{const t=H[0],l=H.pop();if(H.length){H[0]=l;let i=0;for(;;){let m=i,c=2*i+1;if(c<H.length&&H[c][0]<H[m][0])m=c;if(c+1<H.length&&H[c+1][0]<H[m][0])m=c+1;if(m===i)break;[H[m],H[i]]=[H[i],H[m]];i=m}}return t[1]};
    const h=c=>{const x=Math.abs(c%nx-ex),z=Math.abs((c/nx|0)-ez);return Math.max(x,z)+.414*Math.min(x,z)};
    g.G[s]=0;g.V[s]=id;g.F[s]=-1;hp(s,h(s)); let ok=false;
    while(H.length){const c=po();if(g.D[c]===id)continue;g.D[c]=id;if(c===e){ok=true;break}const x=c%nx,z=c/nx|0;
      for(let dz=-1;dz<=1;dz++)for(let dx=-1;dx<=1;dx++){if(!dx&&!dz)continue;const X=x+dx,Z=z+dz;if(X<0||Z<0||X>=nx||Z>=nz)continue;const q=Z*nx+X;if(k[q]||dx&&dz&&(k[z*nx+X]||k[Z*nx+x]))continue;
        const w=g.G[c]+(dx&&dz?1.414:1);if(g.V[q]!==id||w<g.G[q]){g.V[q]=id;g.G[q]=w;g.F[q]=c;hp(q,w+h(q)*1.1)}}}
    if(!ok) return [b]; const o=[];let c=e;while(c!==-1&&c!==s){o.push(this.pos(c));c=g.F[c]} o.reverse();
    const r=[]; let i=-1; let cur=a; while(i<o.length-1){let j=Math.min(o.length-1,i+10);while(j>i+1&&!this.walk(cur,o[j]))j--;r.push(o[j]);cur=o[j];i=j} return r;
  }
  walk(a,b){const d=Math.hypot(b.x-a.x,b.z-a.z),n=Math.ceil(d/.3);for(let i=1;i<=n;i++)if(!this.free(a.x+(b.x-a.x)*i/n,a.z+(b.z-a.z)*i/n))return false;return true}
  // ——— خريطة الرادار: ظلال مائلة مخزّنة، وطبقة ليل بثقوب ضوء، ومربعات جاهزة للرسم ———
  makeMap(){
    const s=this.mapS=this.X>50?3:8,sea=!!this.sea,p=this.mapP=sea?8:0,CV=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c},Xm=this.X+p,Zm=this.Z+p,w=Xm*2*s,h=Zm*2*s,c=CV(w,h),x=c.getContext('2d');
    x.fillStyle='rgba(222,205,170,.32)';x.fillRect(p*s,p*s,this.X*2*s,this.Z*2*s);
    const L=this.boxes.filter(b=>!(b.y1<.5||b.y0>2.5||b.x1-b.x0>this.X*1.9||b.z1-b.z0>this.Z*1.9)),R=(g,b,dx=0,dz=0)=>g.fillRect((b.x0+Xm+dx)*s,(b.z0+Zm+dz)*s,Math.max(1,(b.x1-b.x0)*s),Math.max(1,(b.z1-b.z0)*s));
    // خيال داكن لكل مجسم يُجرّ بعيدًا عن الشمس وقاعدته ثابتة
    const sh=CV(w,h),y=sh.getContext('2d'),d=this.L.dir,q=Math.min(1.1,Math.hypot(d.x,d.z)/Math.max(.2,d.y)),l=Math.hypot(d.x,d.z)||1;y.fillStyle='#0a1418';for(const b of L){const H=Math.min(b.y1,5)*q*.55,n=Math.ceil(H*s/1.5);for(let i=0;i<=n;i++)R(y,b,-d.x/l*H*i/Math.max(1,n),-d.z/l*H*i/Math.max(1,n))}y.globalCompositeOperation='destination-in';y.fillRect(p*s,p*s,this.X*2*s,this.Z*2*s);x.globalAlpha=.3;x.drawImage(sh,0,0);x.globalAlpha=1;
    for(const b of L){x.fillStyle=b.y1>2?'rgba(16,30,32,.88)':'rgba(16,30,32,.5)';R(x,b)}
    if(this.theme.night){const n=CV(w,h),g=n.getContext('2d');g.fillStyle='rgba(6,12,30,.5)';g.fillRect(p*s,p*s,this.X*2*s,this.Z*2*s);g.globalCompositeOperation='destination-out';const hole=(X,Z,r,a)=>{const o=g.createRadialGradient((X+Xm)*s,(Z+Zm)*s,0,(X+Xm)*s,(Z+Zm)*s,r*s);o.addColorStop(0,`rgba(0,0,0,${a})`);o.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=o;g.fillRect((X+Xm-r)*s,(Z+Zm-r)*s,2*r*s,2*r*s)};for(const q of this.lamps||[])hole(q[0],q[2],6,1);for(const q of this.neons)if(q.on)hole(q.p[0]+q.n[0],q.p[2]+q.n[1],4,.7);x.drawImage(n,0,0)}
    // الماء: صورة الشاطئ معكوسة في لوحة خارجية، تُرسم شرائح أفقية مزاحة
    if(sea){const m=this.mapW=CV(this.X*2*s,p*2*s),g=m.getContext('2d'),W=m.width,H=p*s;const col='#'+lin(this.theme.sea).convertLinearToSRGB().getHexString();g.fillStyle=col;g.fillRect(0,0,W,H*2);for(const k of[0,1]){g.save();g.beginPath();g.rect(0,k*H,W,H);g.clip();g.globalAlpha=.5;g.translate(0,k?H:H);g.scale(1,-1);g.drawImage(c,p*s,k?h-2*H:H,W,H,0,k?-H:0,W,H);g.restore();const f=g.createLinearGradient(0,k*H,0,k*H+H);f.addColorStop(k?0:1,'rgba(0,0,0,0)');f.addColorStop(k?1:0,col);g.fillStyle=f;g.fillRect(0,k*H,W,H)}
      x.fillStyle=col;x.globalAlpha=.55;x.fillRect(0,p*s,p*s,h-2*p*s);x.fillRect(w-p*s,p*s,p*s,h-2*p*s);x.globalAlpha=1}
    const T=16;this.tiles=[];for(let j=0;j<Zm*2/T;j++)for(let i=0;i<Xm*2/T;i++){const a=CV(T*s,T*s);a.getContext('2d').drawImage(c,-i*T*s,-j*T*s);this.tiles.push({a,x:-Xm+i*T,z:-Zm+j*T})}this.mapT=T}
  // المربعات الظاهرة داخل الدائرة وحدها
  drawMap(x,px,pz,R,t){const T=this.mapT;let n=0;for(const q of this.tiles){const dx=Math.max(q.x-px,0,px-q.x-T),dz=Math.max(q.z-pz,0,pz-q.z-T);if(dx*dx+dz*dz<R*R){x.drawImage(q.a,q.x,q.z,T,T);n++}}this.mapN=n;
    const m=this.mapW;if(m)for(const k of[0,1]){if(k?pz+R<this.Z:pz-R>-this.Z)continue;const s=this.mapS,p=this.mapP,N=6,h=p/N;x.globalAlpha=.6;for(let i=0;i<N;i++){const d=k?i:N-1-i,o=Math.sin(t*1.7+i*1.3)*.1*(1+d*.45);x.drawImage(m,0,(k*p+i*h)*s,m.width,h*s,-this.X+o,(k?this.Z:-this.Z-p)+i*h,this.X*2,h+.02)}x.globalAlpha=1}}
  dispose(scene){scene.remove(this.group);const M=new Set(Object.values(Mats.cache).concat(World.decals||[],Nature.gm,Nature.gd,Nature.tm,Nature.cm));this.group.traverse(o=>{if(o.geometry&&!o.geometry.keep)o.geometry.dispose();if(o.isInstancedMesh)o.dispose();for(const m of[].concat(o.material||[]))if(!M.has(m))m.dispose()});for(const k of['roofT','giT','shT','bbT'])if(this[k])this[k].dispose();if(this.sun.shadow.map)this.sun.shadow.map.dispose();Yard.dispose()}
}
