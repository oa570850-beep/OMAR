import {NodeIO,Accessor} from '@gltf-transform/core';import {prune,resample,dedup} from '@gltf-transform/functions';import {MeshoptSimplifier as MS} from 'meshoptimizer';import sharp from 'sharp';import fs from 'fs';
await MS.ready;const io=new NodeIO(),out=process.argv[2];
const mul=(a,b)=>{const r=new Array(16).fill(0);for(let c=0;c<4;c++)for(let i=0;i<4;i++)for(let k=0;k<4;k++)r[c*4+i]+=a[k*4+i]*b[c*4+k];return r};
const ap=(m,p,w=1)=>[0,1,2].map(i=>m[i]*p[0]+m[4+i]*p[1]+m[8+i]*p[2]+m[12+i]*w);
const inv=m=>{ // معكوس مصفوفة أفينية
  const a=m[0],b=m[4],c=m[8],d=m[1],e=m[5],f=m[9],g=m[2],h=m[6],i=m[10],D=a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g);const r=[(e*i-f*h)/D,-(d*i-f*g)/D,(d*h-e*g)/D,0,-(b*i-c*h)/D,(a*i-c*g)/D,-(a*h-b*g)/D,0,(b*f-c*e)/D,-(a*f-c*d)/D,(a*e-b*d)/D,0,0,0,0,1];const t=ap(r,[m[12],m[13],m[14]],0);r[12]=-t[0];r[13]=-t[1];r[14]=-t[2];return r};
const sub=(a,b)=>a.map((x,i)=>x-b[i]),add=(a,b,k=1)=>a.map((x,i)=>x+b[i]*k),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),nrm=a=>{const l=Math.hypot(...a);return a.map(x=>x/l)},cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const COL={Shoes:[.035,.032,.028],'Boot shafts':[.05,.045,.038],Belt:[.09,.07,.05],Buckle:[.05,.05,.05],'Chin strap':[.03,.03,.03]};
function read(doc){const R=doc.getRoot(),sk=R.listSkins()[0],J=sk.listJoints(),names=J.map(j=>j.getName()),I=J.map((_,k)=>sk.getInverseBindMatrices().getElement(k,[])),B=I.map(inv);const at=n=>{const m=B[names.indexOf(n)];return[m[12],m[13],m[14]]};return{R,J,names,I,at}}
// تجميع المثلثات في ثلاث مجموعات: جلد، تمويه، عتاد
function collect(c,keep){
  const G={skin:[],camo:[],gear:[]},eye=[0,0,0];const prims=c.R.listMeshes()[0].listPrimitives();
  {const p=prims.find(p=>p.getMaterial().getName()==='Eyes'),s=new Set(p.getIndices().getArray());for(const i of s){const q=p.getAttribute('POSITION').getElement(i,[]);for(let a=0;a<3;a++)eye[a]+=q[a]/s.size}} c.eye=eye;
  for(const p of prims){const n=p.getMaterial().getName();if(/Eye|Teeth|Tongue|Mouth|details|Buzz|Gun|Poly/.test(n))continue;const P=p.getAttribute('POSITION'),N=p.getAttribute('NORMAL'),U=p.getAttribute('TEXCOORD_0'),W=p.getAttribute('WEIGHTS_0'),Q=p.getAttribute('JOINTS_0'),ix=p.getIndices().getArray();
    const V=i=>{const w=W.getElement(i,[]),j=Q.getElement(i,[]),d=c.names[j[w.indexOf(Math.max(...w))]];return{p:P.getElement(i,[]),n:N.getElement(i,[]),u:U.getElement(i,[]),w,j,d}};
    for(let t=0;t<ix.length;t+=3){const T=[V(ix[t]),V(ix[t+1]),V(ix[t+2])];if(keep&&!keep(T))continue;let g,col=[1,1,1];
      if(n==='Skin'){const h=T.every(v=>/Hand/.test(v.d)),hd=T.some(v=>/Head|Neck|Jaw|Eye/.test(v.d)),y=(T[0].p[1]+T[1].p[1]+T[2].p[1])/3,z=(T[0].p[2]+T[1].p[2]+T[2].p[2])/3;
        if(h){g='gear';col=[.045,.043,.04];for(const v of T){v.u=[v.u[0]*9,v.u[1]*9];v.p=add(v.p,v.n,.0022)}}
        else if(hd&&!(y>eye[1]-.022&&y<eye[1]+.06&&z>eye[2]-.05)){g='gear';col='scarf';for(const v of T){v.u=[v.u[0]*8,v.u[1]*8];v.p=add(v.p,v.n,y<eye[1]-.09?.011:.0045)}} else g='skin'}
      else if(/Fatigue|Helmet/.test(n)){g='camo';
        // قماش أوسع بطيّات بدل اللباس الملتصق
        if(/Fatigue/.test(n))for(const v of T){const pants=/pants/.test(n),[x,y,z]=v.p,arm=/Arm/.test(v.d);if(!pants&&!arm)continue;const k=pants?Math.min(1,Math.max(0,(y-.27)/.08))*Math.min(1,Math.max(0,(1.0-y)/.1)):Math.min(1,Math.max(0,(Math.abs(x)-.2)/.05));const f=Math.sin(y*46+x*21+Math.sin(z*30)*1.3)*Math.sin(z*27+y*13+x*9);v.p=add(v.p,v.n,k*((pants?.013:.007)+f*(pants?.006:.004)+(pants&&y<.42?.007:0)));v.s=1}} else{g='gear';col=COL[n]||'vest';if(n==='Shoes')for(const v of T)v.u=[v.u[0]*5,v.u[1]*5]}
      G[g].push(...T.map(v=>({...v,c:col==='vest'?[1,1,1]:col==='scarf'?[1,.0,.0]:col})))}}
  return G}
// قطع عتاد صلبة مرتبطة بعظمة واحدة
function hard(c,G,bone,ctr,size,col,b=.006){const k=c.names.indexOf(bone),[X,Y,Z]=size.map(s=>s/2),pt=(sx,sy,sz,a)=>[ctr[0]+sx*(X-(a===0?0:b)),ctr[1]+sy*(Y-(a===1?0:b)),ctr[2]+sz*(Z-(a===2?0:b))];
  const face=(v)=>{const n=nrm(cross(sub(v[1],v[0]),sub(v[2],v[0]))),mid=v.reduce((s,q)=>add(s,q,1/v.length),[0,0,0]);if(dot(n,sub(mid,ctr))<0){v.reverse();for(let i=0;i<3;i++)n[i]*=-1}const ax=n.map(Math.abs),m=ax.indexOf(Math.max(...ax));for(let i=1;i<v.length-1;i++)for(const q of[v[0],v[i],v[i+1]])G.gear.push({p:q,n,u:[q[(m+1)%3]*6,q[(m+2)%3]*6],w:[1,0,0,0],j:[k,0,0,0],d:bone,c:col})};
  const S=[-1,1];for(let a=0;a<3;a++)for(const s of S){const o=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([u,w])=>{const q=[0,0,0];q[a]=s;q[(a+1)%3]=u;q[(a+2)%3]=w;return pt(...q,a)});face(o)}
  for(let a=0;a<3;a++)for(const u of S)for(const w of S){const e=(t,f)=>{const q=[0,0,0];q[a]=t;q[(a+1)%3]=u;q[(a+2)%3]=w;return pt(...q,f)};face([e(-1,(a+1)%3),e(1,(a+1)%3),e(1,(a+2)%3),e(-1,(a+2)%3)])}
  for(const x of S)for(const y of S)for(const z of S)face([pt(x,y,z,0),pt(x,y,z,1),pt(x,y,z,2)])}
function goggles(c,G){const k=c.names.indexOf('Head'),e=c.eye,r=.088,cz=e[2]-r+.022,seg=14;const q=(i,y,R)=>{const a=(i/seg-.5)*2.5;return{p:[e[0]+Math.sin(a)*R*.95,y,cz+Math.cos(a)*R],n:[Math.sin(a),0,Math.cos(a)],u:[i*.4,y*6],w:[1,0,0,0],j:[k,0,0,0],d:'Head'}};
  for(const [y0,y1,R,col]of[[-.024,.028,r,[.008,.011,.013]],[-.031,-.022,r+.004,[.02,.02,.02]],[.026,.036,r+.004,[.02,.02,.02]]])for(let i=0;i<seg;i++){const a=q(i,e[1]+y0,R),b=q(i+1,e[1]+y0,R),d=q(i+1,e[1]+y1,R),f=q(i,e[1]+y1,R);for(const v of[a,b,d,a,d,f])G.gear.push({...v,c:col})}}
function index(list){const m=new Map(),v=[],ix=[];for(const q of list){const k=[...q.p,...q.n,...q.u].map(x=>x.toFixed(4)).join()+q.c;let i=m.get(k);if(i===undefined){i=v.length;m.set(k,i);v.push(q)}ix.push(i)}return{v,ix:new Uint32Array(ix)}}
function simp({v,ix},ratio,err){const P=new Float32Array(v.flatMap(q=>q.p));const [r]=MS.simplify(ix,P,3,Math.floor(ix.length*ratio/3)*3,err,[]);const m=new Map(),o=[];const n=r.map(i=>{if(!m.has(i)){m.set(i,o.length);o.push(v[i])}return m.get(i)});return{v:o,ix:n}}
function prim(doc,buf,{v,ix},mat,skin=true){const A=(t,T,arr,norm)=>doc.createAccessor().setType(t).setArray(new T(arr)).setBuffer(buf).setNormalized(!!norm);
  const p=doc.createPrimitive().setMaterial(mat).setIndices(A('SCALAR',v.length<65536?Uint16Array:Uint32Array,ix)).setAttribute('POSITION',A('VEC3',Float32Array,v.flatMap(q=>q.p))).setAttribute('NORMAL',A('VEC3',Int8Array,v.flatMap(q=>nrm(q.n).map(x=>Math.round(x*127))),1)).setAttribute('TEXCOORD_0',A('VEC2',Float32Array,v.flatMap(q=>q.u))).setAttribute('COLOR_0',A('VEC4',Uint8Array,v.flatMap(q=>[...q.c.map(x=>Math.round(x*255)),255]),1));
  if(skin){p.setAttribute('JOINTS_0',A('VEC4',Uint8Array,v.flatMap(q=>q.j)));p.setAttribute('WEIGHTS_0',A('VEC4',Uint8Array,v.flatMap(q=>{const s=q.w.reduce((a,b)=>a+b,0),r=q.w.map(x=>Math.round(x/s*255));r[r.indexOf(Math.max(...r))]+=255-r.reduce((a,b)=>a+b,0);return r}),1))}return p}
// وضعية أول إطار من حركة معيّنة
function pose(c,anim){for(const ch of c.R.listAnimations().find(a=>a.getName()===anim).listChannels()){const o=ch.getSampler().getOutput().getElement(0,[]),n=ch.getTargetNode(),p=ch.getTargetPath();if(p==='rotation')n.setRotation(nrm(o));if(p==='translation')n.setTranslation(o);if(p==='scale')n.setScale(o)}return c.J.map((j,k)=>mul(j.getWorldMatrix(),c.I[k]))}
function gunFrame(c,S,pistol){const w=c.names.indexOf('WeaponR'),pts=[];for(const p of c.R.listMeshes()[0].listPrimitives()){if(!/Gunmetal/.test(p.getMaterial().getName()))continue;for(const i of new Set(p.getIndices().getArray()))pts.push(ap(S[w],p.getAttribute('POSITION').getElement(i,[])))}
  const m=pts.reduce((s,p)=>add(s,p,1/pts.length),[0,0,0]);let d=[0,0,1];for(let k=0;k<40;k++){let q=[0,0,0];for(const p of pts){const r=sub(p,m);q=add(q,r,dot(r,d))}d=nrm(q)}if(d[2]<0)d=d.map(x=>-x);
  const z=d.map(x=>-x),x=nrm(cross([0,1,0],z)),y=cross(z,x),jw=n=>{const M=c.J[c.names.indexOf(n)].getWorldMatrix();return[M[12],M[13],M[14]]};
  const palm=['RightHand','RightHandMiddle1','RightHandMiddle2','RightHandThumb2','RightHandRing2'].map(jw).reduce((s,p)=>add(s,p,.2),[0,0,0]);const g=[-.0,-.035,.035],o=add(add(add(palm,x,-g[0]),y,-g[1]),z,-g[2]);
  // محور السبطانة يحدّد الموضع الجانبي
  const off=dot(sub(m,o),x);const O=add(o,x,off);console.log('dir',d.map(v=>v.toFixed(2)),'side',off.toFixed(3),'barrelY',dot(sub(m,O),y).toFixed(3));return[...x,0,...y,0,...z,0,...O,1]}
const D=await io.read('../out_low/The_Soldier.glb'),L=read(D),M1=read(await io.read('../out_medium/The_Soldier.glb')),M2=read(await io.read('../out_pistol/The_Soldier.glb'));
const G=collect(L);goggles(L,G);const e=L.eye,h=L.at('Head'),s2=L.at('Spine2');console.log('eye',e,'head',h,'spine2',s2);
const K=[.025,.025,.025],T=[1,1,1];for(const s of[-1,1]){hard(L,G,'Head',[s*.094,e[1]-.012,e[2]-.085],[.035,.075,.06],K,.012);hard(L,G,'Head',[s*.108,e[1]+.055,e[2]-.075],[.012,.022,.1],K,.004)}
hard(L,G,'Head',[.06,e[1]-.075,e[2]-.01],[.008,.008,.09],K,.002);hard(L,G,'Head',[0,e[1]+.095,e[2]+.012],[.045,.05,.03],K,.006);
const back=s2[2]-.17;hard(L,G,'Spine2',[0,s2[1]+.03,back],[.27,.34,.12],T,.03);hard(L,G,'Spine2',[0,s2[1]-.04,back-.075],[.2,.17,.06],T,.02);hard(L,G,'Spine2',[.17,s2[1]+.02,back+.01],[.07,.2,.08],T,.018);hard(L,G,'Spine2',[-.1,s2[1]+.29,back+.02],[.007,.28,.007],K,.001);
hard(L,G,'Spine2',[.1,s2[1]+.09,s2[2]+.155],[.055,.1,.035],K,.008);
const buf=D.getRoot().listBuffers()[0],skNode=D.getRoot().listNodes().find(n=>n.getMesh()),mesh0=skNode.getMesh(),skin=skNode.getSkin();const mats=Object.fromEntries(['skin','camo','gear'].map((n,i)=>[n,D.createMaterial(n).setBaseColorFactor([1-i*.1,1,1,1]).setRoughnessFactor(.85).setMetallicFactor(0)]));
const shr=async(f,n,q=84)=>D.createTexture(n).setImage(await sharp(f).resize(1024,1024).jpeg({quality:q}).toBuffer()).setMimeType('image/jpeg');const img=n=>L.R.listTextures().find(t=>t.getName()===n).getImage();
fs.writeFileSync('skin.jpg',await sharp(Buffer.from(img('skin_young_caucasian_male_bare.jpg'))).resize(512,512).jpeg({quality:84}).toBuffer());
fs.writeFileSync('camo_ref.png',img('gen_dcsvg.png'));fs.writeFileSync('vest_ref.png',img('gen_1y3ekpb.png'));
const vn=await sharp(Buffer.from(img('gen_1y3ekpb_n.png'))).resize(512,512).jpeg({quality:86}).toBuffer();fs.writeFileSync('fabric_n.jpg',vn);fs.writeFileSync('fabric.jpg',await sharp(Buffer.from(img('gen_1y3ekpb.png'))).resize(512,512).grayscale().normalise().linear(.45,140).jpeg({quality:84}).toBuffer());
function smooth(l){const m=new Map(),K=v=>v.p.map(x=>Math.round(x*2e3)).join();for(let t=0;t<l.length;t+=3){if(!l[t].s)continue;const f=cross(sub(l[t+1].p,l[t].p),sub(l[t+2].p,l[t].p));for(let i=0;i<3;i++){const k=K(l[t+i]);m.set(k,add(m.get(k)||[0,0,0],f))}}for(const v of l)if(v.s){const n=m.get(K(v));if(n&&Math.hypot(...n)>1e-9){const q=nrm(n);v.n=dot(q,v.n)>0?q:v.n}}}
smooth(G.camo);const idx={};for(const g in G)idx[g]=index(G[g]);
for(const [n,r,er]of[['lod0',{skin:.9,camo:.7,gear:.52},.0035],['lod1',{skin:.25,camo:.14,gear:.1},.05]]){const m=D.createMesh(n);let t=0;for(const g in idx){const s=simp(idx[g],r[g],er);t+=s.ix.length/3;m.addPrimitive(prim(D,buf,s,mats[g]))}console.log(n,'tris',t);const nd=D.createNode(n).setMesh(m).setSkin(skin);skNode.getParentNode()?skNode.getParentNode().addChild(nd):D.getRoot().listScenes()[0].addChild(nd)}
skNode.dispose();mesh0.dispose();
// ذراعا المنظور الأول
const meta={};
for(const [nm,c,an]of[['rifle',M1,'Rifle aim idle'],['pistol',M2,'Pistol aim']]){const S=pose(c,an),F=gunFrame(c,S,nm==='pistol'),Fi=inv(F);
  if(nm==='rifle'){const w=c.names.indexOf('WeaponR'),l=mul(inv(c.J[w].getWorldMatrix()),F);const wn=L.J[L.names.indexOf('WeaponR')];wn.addChild(D.createNode('Grip').setMatrix(l))}
  for(const side of['Left','Right']){const A=collect(c,T=>T.every(v=>v.w.reduce((s,w,i)=>s+(new RegExp('^'+side+'(ForeArm|Hand)').test(c.names[v.j[i]])?w:0),0)>.12));const N=D.createNode(nm+side),m=D.createMesh(nm+side);let t=0;
    for(const g of['camo','gear']){if(!A[g].length)continue;for(const v of A[g]){let P=[0,0,0],Q=[0,0,0],W=0;v.w.forEach((w,i)=>{if(!w)return;W+=w;P=add(P,ap(S[v.j[i]],v.p),w);Q=add(Q,ap(S[v.j[i]],v.n,0),w)});v.p=ap(Fi,P.map(x=>x/W));v.n=nrm(ap(Fi,Q,0))}const s=simp(index(A[g]),.85,.002);t+=s.ix.length/3;m.addPrimitive(prim(D,buf,s,mats[g],false))}
    const jw=n=>{const q=c.J[c.names.indexOf(n)].getWorldMatrix();return ap(Fi,[q[12],q[13],q[14]])},palm=['Hand','HandMiddle1','HandMiddle2','HandThumb2'].map(x=>jw(side+x)).reduce((s,p)=>add(s,p,.25),[0,0,0]);meta[nm+side]=palm;console.log(nm+side,'tris',t,'palm',palm.map(x=>x.toFixed(3)),'elbow',jw(side+'ForeArm').map(x=>x.toFixed(3)));N.setMesh(m).setExtras({palm});D.getRoot().listScenes()[0].addChild(N)}}
const ID={'Rifle idle (low ready)':'idle','Rifle aim idle':'aim','Rifle run':'run','Rifle walk (aiming)':'walk','Rifle walk back (aiming)':'back','Rifle strafe left (aiming)':'left','Rifle strafe right (aiming)':'right','Crouch aim idle':'caim','Crouch walk (aiming)':'cwalk','Rifle sprint':'sprint','Rifle reload':'reload','Rifle death (fall forward)':'deathF','Rifle death (fall backward)':'deathB','Rifle hit from front':'hit','Jump (in air)':'air'};
for(const a of D.getRoot().listAnimations()){a.setName(ID[a.getName()]);for(const ch of a.listChannels()){const n=ch.getTargetNode()?.getName()||'';if(ch.getTargetPath()==='weights'||ch.getTargetPath()==='scale'||/_End|Jaw|Eye|4$/.test(n)){ch.dispose()}}for(const s of a.listSamplers())if(!s.listParents().some(p=>p.propertyType==='AnimationChannel'))s.dispose()}
await D.transform(resample(),dedup(),prune({keepLeaves:true,keepExtras:true,keepAttributes:true}));
await io.write(out,D);console.log((fs.statSync(out).size/1e6).toFixed(2),'MB',D.getRoot().listAnimations().map(a=>a.getName()+':'+a.listChannels().length).join(' '))
