'use strict';
// الأداء: حدّ الإطارات، والضبط التلقائي الذي يخفّض الأقل أثرًا في الصورة أولًا ثم يعيده حين يتسع الوقت
const Perf={
  // 1: الظل والانعكاس بالتناوب، 2: بلا ضبابية، ثم تهبط الدقة خطوات صغيرة، ومن 4: بلا انعكاس
  MAX:9,SC:[1,1,1,.92,.92,.85,.78,.72,.66,.6],lv:0,t:0,n:0,bad:0,ok:0,need:8,prob:0,fut:0,from:0,fb:0,rest:0,
  min:()=>I.touch?1:0,
  // ترشيح الخامات المائلة: يكلّف الهاتف نحو ربع زمن التلوين
  af:()=>S.set.q>1?8:I.touch?S.set.q?2:1:4,
  scale(){return S.set.dyn?this.SC[this.lv]:1},
  half(){return Math.max(S.set.dyn?this.lv:0,this.min())>=1},
  blur(){return !!S.set.mb&&!(S.set.dyn&&this.lv>=2)},
  ref(){return !!S.set.rf&&!(S.set.dyn&&this.lv>=4)},
  cap(){if(G.state==='play')return G.paused?20:S.set.fps;return I.touch?30:S.set.fps},
  nx:0,
  // موعد متراكم: المعدل صحيح ولو لم يكن تردد الشاشة من مضاعفات الحد
  skip(now){const c=this.cap();if(!c)return false;const d=1000/c;if(now<this.nx-1.5&&this.nx-now<=d)return true;this.nx=Math.max(this.nx+d,now-d*.5);if(this.nx>now+d)this.nx=now+d;return false},
  reset(){this.lv=this.min();this.t=this.n=this.bad=this.ok=this.fut=this.prob=this.fb=this.rest=0;this.need=8},
  // يبدأ من الدرجة التي ناسبت هذا الجهاز في آخر مباراة، والهاتف الضعيف يبدأ أخف
  start(){this.reset();if(!S.set.dyn)return;const weak=I.touch&&((navigator.deviceMemory||8)<=3||(navigator.hardwareConcurrency||8)<=2);this.lv=clamp(S.lv===undefined?(weak?4:0):S.lv,this.min(),this.MAX)},
  set(l){const a=this.scale();this.lv=clamp(l,this.min(),this.MAX);S.lv=this.lv;if(this.scale()!==a)G.sizePx()},
  // نافذة كل 1.5 ثانية: نافذتان بطيئتان تنزلان درجة، و12 ثانية سلسة ترفعان درجة
  tick(raw){
    if(G.state!=='play'||G.paused||raw>=.25)return;this.t+=raw;this.n++;if(this.t<1.5)return;const f=G.fps=this.n/this.t,w=this.t;this.t=this.n=0;
    const e=$('fps');if(!e.hidden)e.textContent=Math.round(f)+' إطارًا، دقة '+Math.round(G.pr/G.pr0*100)+'٪';
    if(!S.set.dyn)return;if(this.rest>0){this.rest-=w;return}const T=Math.min(S.set.fps||60,60);
    if(f<T*.86){this.ok=0;if(++this.bad>1&&this.lv<this.MAX){this.bad=0;
        // خفض لا يغيّر شيئًا يعني أن السبب ليس الرسم (توفير طاقة مثلًا): أعد الجودة وتوقف
        if(this.fb&&f<this.fb*1.04){if(++this.fut>=3){this.set(this.from);this.fut=0;this.fb=0;this.rest=90;return}}else{this.fut=0;this.from=this.lv}
        if(this.prob>0)this.need=Math.min(64,this.need*2);this.fb=f;this.set(this.lv+(f<T*.42?3:f<T*.65?2:1))}}
    else{this.bad=0;if(this.fb&&f>=this.fb*1.04){this.fb=0;this.fut=0}if(this.prob>0)this.prob--;if(f>T*.96&&this.lv>this.min()&&++this.ok>=this.need){this.ok=0;this.prob=4;this.fb=0;this.set(this.lv-1)}}
  },
  // تخفيف مظلّلات الإضاءة قبل ترجمتها. للجميع: لا يُحسب ضوء لا يصل. للهاتف: ظل بأربع عيّنات، وقراءة واحدة لخريطة البيئة
  chunks(){
    const C=THREE.ShaderChunk,rep=(k,a,b)=>{const s=C[k].replace(a,b);if(s===C[k])console.error('chunk',k);C[k]=s};
    rep('lights_fragment_begin',/RE_Direct\( directLight/g,'if ( directLight.visible ) RE_Direct( directLight');
    rep('lights_fragment_begin','all( bvec2( directLight.visible, receiveShadow ) ) ? getShadow( directionalShadowMap','( receiveShadow && dot( geometry.normal, directLight.direction ) > 0.0 ) ? getShadow( directionalShadowMap');
    if(!I.touch)return;
    rep('shadowmap_pars_fragment',/#elif defined\( SHADOWMAP_TYPE_PCF_SOFT \)[\s\S]*?#elif defined\( SHADOWMAP_TYPE_VSM \)/,`#elif defined( SHADOWMAP_TYPE_PCF_SOFT )
      vec2 ts=1./shadowMapSize,uv=shadowCoord.xy*shadowMapSize-.5,f=fract(uv);uv=(floor(uv)+.5)*ts;float z=shadowCoord.z;
      shadow=mix(mix(texture2DCompare(shadowMap,uv,z),texture2DCompare(shadowMap,uv+vec2(ts.x,0.),z),f.x),mix(texture2DCompare(shadowMap,uv+vec2(0.,ts.y),z),texture2DCompare(shadowMap,uv+ts,z),f.x),f.y);
    #elif defined( SHADOWMAP_TYPE_VSM )`);
    // الضوء المحيط من المعاملات الكروية (Gfx.probe)، وانعكاس الأسطح الخشنة منها أيضًا
    rep('lights_fragment_begin','irradiance += getLightProbeIrradiance( lightProbe, geometry );','');
    rep('lights_fragment_maps','iblIrradiance += getLightProbeIndirectIrradiance( geometry, maxMipLevel );','iblIrradiance += envMapIntensity * max( shGetIrradianceAt( inverseTransformDirection( geometry.normal, viewMatrix ), lightProbe ), vec3( 0.0 ) );');
    rep('lights_fragment_maps','radiance += getLightProbeIndirectRadiance( geometry.viewDir, geometry.normal, material.specularRoughness, maxMipLevel );',`if ( material.specularRoughness > 0.72 ) {
      vec3 rR = normalize( mix( reflect( - geometry.viewDir, geometry.normal ), geometry.normal, material.specularRoughness * material.specularRoughness ) );
      radiance += envMapIntensity * RECIPROCAL_PI * max( shGetIrradianceAt( inverseTransformDirection( rR, viewMatrix ), lightProbe ), vec3( 0.0 ) );
    } else radiance += getLightProbeIndirectRadiance( geometry.viewDir, geometry.normal, material.specularRoughness, maxMipLevel );`);
    // ميل السطح الدقيق يتلاشى بعد 22 مترًا ولا يُقرأ بعد 34
    rep('normal_fragment_maps','vec3 mapN = texture2D( normalMap, vUv ).xyz * 2.0 - 1.0;\n\tmapN.xy *= normalScale;','float nmF = smoothstep( 34.0, 22.0, length( vViewPosition ) ); vec3 mapN = vec3( 0.0, 0.0, 1.0 ); if ( nmF > 0.0 ) { mapN = texture2D( normalMap, vUv ).xyz * 2.0 - 1.0; mapN.xy *= normalScale * nmF; }');
    rep('normal_fragment_maps','normal = perturbNormal2Arb(','if ( nmF > 0.0 ) normal = perturbNormal2Arb(');
    rep('cube_uv_reflection_fragment','float mipF = fract( mip );','mip = floor( mip + 0.5 ); float mipF = 0.0;')
  },
  // حزمة الجودة العامة تضبط الخيارات المفصّلة، ويمكن تغيير كل خيار بعدها وحده
  preset(q){Object.assign(S.set,{q,sh:q===0||I.touch&&q===1?1:2,rf:1,rain:q?2:1})},
  apply(k){
    if(k==='q'){this.preset(S.set.q);Gfx.coats()}
    if(k==='showF')$('fps').hidden=!S.set.showF;
    if(k==='rain'){Neon.drops();return}
    if(['q','mb','res','sh','rf','dyn'].includes(k)){Gfx.shQ=null;this.reset();S.lv=this.lv;G.resize()}
  }
};
