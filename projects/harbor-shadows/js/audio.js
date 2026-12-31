'use strict';
// أصوات مولَّدة بالكامل برمجيًا (بلا ملفات)
const Snd = {
  ctx:null, out:null, noise:null, beat:null,
  init(){
    if(this.ctx){ if(this.ctx.state==='suspended') this.ctx.resume().catch(()=>{}); return }
    try{
      const C=window.AudioContext||window.webkitAudioContext, c=this.ctx=new C();
      const comp=c.createDynamicsCompressor(); this.out=c.createGain(); this.out.gain.value=S.set.vol;
      const lp=this.lp=c.createBiquadFilter();lp.type='lowpass';lp.frequency.value=20000;lp.Q.value=.3;this.out.connect(lp);lp.connect(comp);comp.connect(c.destination);
      // صدى المكان: ارتدادات متفرقة ثم ذيل خافت
      const n=I.touch?.7:1.5,L=c.sampleRate*n|0,ir=c.createBuffer(2,L,c.sampleRate);for(let q=0;q<2;q++){const a=ir.getChannelData(q);let z=0;for(let i=0;i<L;i++){const t=i/L;z+=(Math.random()*2-1-z)*(.5-.38*t);a[i]=z*Math.pow(1-t,3.2)*.5}for(const m of[.031,.067,.113,.19,.29]){const k=(m*(1+q*.12+Math.random()*.1))*c.sampleRate|0;for(let i=0;i<180&&k+i<L;i++)a[k+i]+=(Math.random()*2-1)*(1-i/180)*(.6-m)}}
      const cv=this.rv=c.createConvolver();cv.buffer=ir;const rg=this.rg=c.createGain();rg.gain.value=.5;cv.connect(rg);rg.connect(this.out);
      const b=this.noise=c.createBuffer(1,c.sampleRate*2,c.sampleRate), d=b.getChannelData(0);
      for(let i=0;i<d.length;i++) d[i]=Math.random()*2-1;
      const s=c.createBufferSource(), f=c.createBiquadFilter(), g=c.createGain(), l=c.createOscillator(), lg=c.createGain();
      s.buffer=b; s.loop=true; f.type='lowpass'; f.frequency.value=420; g.gain.value=.035; l.frequency.value=.12; lg.gain.value=.02;
      l.connect(lg); lg.connect(g.gain); s.connect(f); f.connect(g); g.connect(this.out); s.start(); l.start();
    }catch(e){this.ctx=null}
  },
  vol(v){ if(this.out) this.out.gain.value=v },
  // المسافة والاتجاه بالنسبة إلى الكاميرا
  place(pos,far){
    if(!pos||!window.G||!G.cam) return {v:1,p:0};
    const dx=pos.x-G.cam.position.x, dz=pos.z-G.cam.position.z, d=Math.hypot(dx,dz), y=G.look.yaw;
    return {v:far?1/(1+d*.02):1/(1+d*.09+d*d*.0025), p:d<1?0:clamp((dx*Math.cos(y)-dz*Math.sin(y))/d,-1,1)*.8, d};
  },
  burst(o,pos){
    const c=this.ctx; if(!c) return; const {v,p,d=0}=this.place(pos,o.far); if(v<.015) return;
    const t=c.currentTime+(o.at||0), s=c.createBufferSource(), f=c.createBiquadFilter(), g=c.createGain(), n=c.createStereoPanner?c.createStereoPanner():c.createGain();
    if(n.pan) n.pan.value=p; s.buffer=this.noise; f.type=o.type||'lowpass'; f.Q.value=o.q||.7;
    const f0=o.f/(1+d*.02); f.frequency.setValueAtTime(f0,t); f.frequency.exponentialRampToValueAtTime(Math.max(40,f0*(o.fe||.2)),t+o.len);
    g.gain.setValueAtTime(o.v*v,t); g.gain.exponentialRampToValueAtTime(.0008,t+o.len);
    s.connect(f); f.connect(g); g.connect(n); n.connect(this.out); if(o.rv&&this.rv){const w=c.createGain();w.gain.value=o.rv;n.connect(w);w.connect(this.rv)} s.start(t,Math.random()*1.5,o.len+.02);
  },
  tone(o,pos){
    const c=this.ctx; if(!c) return; const {v,p}=this.place(pos,o.far); if(v<.015) return;
    const t=c.currentTime+(o.at||0), s=c.createOscillator(), g=c.createGain(); s.type=o.w||'sine';
    s.frequency.setValueAtTime(o.f,t); if(o.fe) s.frequency.exponentialRampToValueAtTime(o.fe,t+o.len);
    g.gain.setValueAtTime(.0008,t); g.gain.linearRampToValueAtTime(o.v*v,t+(o.a||.004)); g.gain.exponentialRampToValueAtTime(.0008,t+o.len);
    s.connect(g); if(p&&c.createStereoPanner){const n=c.createStereoPanner();n.pan.value=p;g.connect(n);n.connect(this.out)}else g.connect(this.out); s.start(t); s.stop(t+o.len+.02);
  },
  shot(id,sil,pos){
    if(id==='qaws'){this.tone({f:190,fe:70,len:.16,v:.35,w:'triangle'},pos);this.burst({type:'bandpass',f:1500,q:2,len:.09,v:.3},pos);return}
    if(sil){this.burst({f:1500,len:.09,v:.28},pos);this.tone({f:320,fe:90,len:.06,v:.1},pos);return}
    const k={saqr:[3200,.2,.55,150],wamid:[4200,.13,.42,200],sayl:[2600,.24,.6,120],nab:[3000,.32,.65,120],mada:[2400,.7,.95,85],raad:[1900,.42,.9,90],shazya:[4600,.15,.45,220],zair:[2500,.26,.65,105],hubub:[3400,.18,.52,160],nahl:[4800,.1,.36,240],isar:[4700,.11,.38,235],mitraqa:[2300,.36,.8,95]}[id]||[2600,.14,.4,160];
    // طبقات الطلقة: فرقعة، جسم، دفعة منخفضة، ثم ذيل الصدى. البعيد يصل متأخرًا ومكتومًا، وما خلف الجدار أخفت
    const d=pos?Feel.dist(pos):0,at=Math.min(.45,d/343),oc=pos&&d>4&&G.map&&!G.map.clear(G.cam.position,{x:pos.x,y:pos.y+1.4,z:pos.z})?1:0,q=rnd(.95,1.06),f=oc?.4:1,v=k[2]*(oc?.62:1);
    if(d<30&&!oc)this.burst({type:'highpass',f:3200*q,fe:.8,len:.022,v:v*.75,at},pos);
    this.burst({f:k[0]*q*f,len:k[1],v,at,rv:pos?.5:.75},pos);this.burst({type:'bandpass',f:520*q*f,q:.9,len:k[1]*.8,v:v*.7,at},pos);this.tone({f:k[3]*q,fe:38,len:k[1]*.75,v:v*.95,at},pos);
    this.burst({f:600,len:k[1]*2.8,v:v*.16,at:at+.05},pos);
    if(!pos)this.burst({type:'bandpass',f:2700,q:5,len:.03,v:.13,at:.045});
  },
  boom(pos){const d=pos?Feel.dist(pos):0,at=Math.min(.5,d/343);this.burst({type:'highpass',f:1800,fe:.5,len:.05,v:.7,at},pos);this.burst({f:900,len:1.3,v:1.1,fe:.08,at,rv:.9},pos);this.burst({f:190,len:1.9,v:.7,fe:.3,at:at+.08},pos);this.tone({f:90,fe:26,len:.9,v:1,at},pos)},
  // ارتطام الرصاص حسب المادة
  ricochet(k,p){if(!this.ctx)return;const t=this.ctx.currentTime;if(t-(this.rt||0)<.03)return;this.rt=t;const q=rnd(.85,1.2);
    if(k==='metal'){this.burst({type:'bandpass',f:3300*q,q:9,fe:.7,len:.13,v:.3},p);if(Math.random()<.3)this.tone({f:2600*q,fe:700,len:.34,v:.05},p)}
    else if(k==='wood')this.burst({type:'bandpass',f:620*q,q:2.5,len:.07,v:.36},p);else if(k==='glass')this.burst({type:'highpass',f:4200*q,fe:.9,len:.16,v:.16},p);
    else if(k==='sand')this.burst({f:700*q,len:.09,v:.22},p);else this.burst({type:'bandpass',f:1500*q,q:1.4,len:.07,v:.26},p)},
  crack(p){this.burst({type:'highpass',f:2600,fe:.6,len:.035,v:.5},p);this.burst({type:'bandpass',f:1900,q:3,fe:.35,len:.16,v:.2,at:.015},p)},
  shellHit(p,s){const k=Feel.ground()==='sand';if(k)return;const f=(s>1.8?1300:4300/s)*rnd(.92,1.1);this.tone({f,len:.11,v:.035},p);this.tone({f:f*1.52,len:.07,v:.02,at:.004},p)},
  // انفجار قريب: طنين الأذن وكتم مؤقت
  ring(k){if(!this.ctx||G.state!=='play')return;this.mu=Math.max(this.mu||0,k*2.2);this.tone({f:3850,len:2.2*k+.4,v:.045*k,a:.05})},
  // صوت الجسد: كتم ونبض عند الصحة المنخفضة
  life(h,dt){const c=this.ctx;if(!c||!this.lp)return;this.mu=Math.max(0,(this.mu||0)-dt);const F=this.mu>0?Math.min(20000,500+Math.pow(Math.max(0,1.4-this.mu),2)*6000):h<.35?1700+h*9000:20000;if(Math.abs((this.lf||0)-F)>120){this.lf=F;this.lp.frequency.setTargetAtTime(F,c.currentTime,.09)}
    if(h<.35&&h>0&&(this.hb=(this.hb||0)-dt)<0){this.hb=.62+h;for(const at of[0,.17])this.tone({f:62,fe:38,len:.15,v:.42,at})}},
  // معركة بعيدة خلف الأفق
  distant(){if(!this.ctx||document.hidden)return;if(Math.random()<.3){this.burst({f:150,fe:.3,len:2,v:.09,rv:.5});return}const n=2+Math.random()*5|0,g=rnd(.085,.14);for(let i=0;i<n;i++)this.burst({f:480,len:.12,v:.03,at:i*g,rv:.6})},
  slow(){this.tone({f:150,fe:32,len:1.5,v:.5});this.burst({f:1400,fe:.05,len:1.3,v:.3})},
  step(pos,v=.07){const s=Feel.ground()==='sand',w=G.map&&G.map.theme.wet;if(s){this.burst({f:520,len:.1,v:v*.9},pos);this.burst({type:'bandpass',f:2400,q:.8,len:.08,v:v*.22,at:.02},pos)}else{this.burst({f:820,len:.05,v},pos);this.burst({type:'bandpass',f:1700,q:2,len:.025,v:v*.5},pos);if(w)this.burst({type:'highpass',f:2600,fe:.7,len:.1,v:v*.28,at:.02},pos)}},
  click(at=0,f=2600){this.burst({type:'bandpass',f,q:3,len:.045,v:.3,at})},
  reload(t){this.click(t*.2,1500);this.burst({type:'bandpass',f:900,q:2,len:.09,v:.12,at:t*.24});this.click(t*.64,1900);this.burst({f:500,len:.06,v:.22,at:t*.65});this.click(t*.84,2600);this.click(t*.92,3200)},
  hit(h){this.tone({f:h?1900:1250,len:.06,v:.13,w:'triangle'})},
  kill(){[784,1175].forEach((f,i)=>this.tone({f,len:.16,v:.15,w:'triangle',at:i*.07}))},
  medal(n){[587,740,880,1175].slice(0,2+Math.min(n,2)).forEach((f,i)=>this.tone({f,len:.28,v:.1,at:i*.08,w:'triangle'}))},
  hurt(){this.burst({f:380,len:.14,v:.4})},
  ui(){this.tone({f:660,fe:880,len:.07,v:.07,w:'triangle'})},
  capture(good){(good?[440,587,880]:[440,349,262]).forEach((f,i)=>this.tone({f,len:.3,v:.12,at:i*.11,w:'triangle'}))},
  radio(){this.burst({type:'bandpass',f:2100,q:1.5,len:.09,v:.12});this.tone({f:980,len:.05,v:.03,w:'square',at:.07})},
  thunder(){this.burst({f:260,fe:.25,len:2.6,v:.8});this.tone({f:58,fe:30,len:1.8,v:.35})},
  whoosh(pos){this.burst({type:'bandpass',f:300,fe:9,len:1.6,v:.7,q:1},pos)},
  end(win){(win?[294,370,440,587,740]:[440,392,311,294]).forEach((f,i)=>{this.tone({f,len:.9,v:.14,at:i*.16,w:'triangle'});this.tone({f:f/2,len:1,v:.1,at:i*.16})})},
  // إيقاع الردهة: مقسوم مع لحن على مقام الحجاز
  music(on){
    clearInterval(this.beat); this.beat=null; if(!on||!this.ctx||!S.set.music) return;
    let i=0; const mel=[0,0,1,0,4,0,1,0,5,0,4,0,1,0,0,0,7,0,5,0,4,0,1,0,4,0,1,0,0,0,0,0], semi={0:0,1:1,4:4,5:5,7:7};
    this.beat=setInterval(()=>{
      if(document.hidden) return; const b=i%8;
      if(b===0||b===4) this.tone({f:120,fe:52,len:.25,v:.2});
      if(b===1||b===3||b===6) this.burst({type:'bandpass',f:2300,q:2,len:.06,v:.07});
      if(i%2===0&&mel[i%32]!==0||i%16===0) this.tone({f:146.8*2**(semi[mel[i%32]]/12)*2,len:.55,v:.045,w:'triangle',a:.02});
      if(i%16===0) this.tone({f:73.4,len:3,v:.1,a:.3,w:'sawtooth'}); i++;
    },210);
  }
};
