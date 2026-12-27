'use strict';
// أصوات مولَّدة بالكامل برمجيًا (بلا ملفات)
const Snd = {
  ctx:null, out:null, noise:null, beat:null,
  init(){
    if(this.ctx){ if(this.ctx.state==='suspended') this.ctx.resume().catch(()=>{}); return }
    try{
      const C=window.AudioContext||window.webkitAudioContext, c=this.ctx=new C();
      const comp=c.createDynamicsCompressor(); this.out=c.createGain(); this.out.gain.value=S.set.vol;
      this.out.connect(comp); comp.connect(c.destination);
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
    s.connect(f); f.connect(g); g.connect(n); n.connect(this.out); s.start(t,Math.random()*1.5,o.len+.02);
  },
  tone(o,pos){
    const c=this.ctx; if(!c) return; const {v}=this.place(pos,o.far); if(v<.015) return;
    const t=c.currentTime+(o.at||0), s=c.createOscillator(), g=c.createGain(); s.type=o.w||'sine';
    s.frequency.setValueAtTime(o.f,t); if(o.fe) s.frequency.exponentialRampToValueAtTime(o.fe,t+o.len);
    g.gain.setValueAtTime(.0008,t); g.gain.linearRampToValueAtTime(o.v*v,t+(o.a||.004)); g.gain.exponentialRampToValueAtTime(.0008,t+o.len);
    s.connect(g); g.connect(this.out); s.start(t); s.stop(t+o.len+.02);
  },
  shot(id,sil,pos){
    if(id==='qaws'){this.tone({f:190,fe:70,len:.16,v:.35,w:'triangle'},pos);this.burst({type:'bandpass',f:1500,q:2,len:.09,v:.3},pos);return}
    if(sil){this.burst({f:1500,len:.09,v:.28},pos);this.tone({f:320,fe:90,len:.06,v:.1},pos);return}
    const k={saqr:[3200,.2,.55,150],wamid:[4200,.13,.42,200],sayl:[2600,.24,.6,120],nab:[3000,.32,.65,120],mada:[2400,.7,.95,85],raad:[1900,.42,.9,90],shazya:[4600,.15,.45,220],zair:[2500,.26,.65,105],hubub:[3400,.18,.52,160],nahl:[4800,.1,.36,240],isar:[4700,.11,.38,235],mitraqa:[2300,.36,.8,95]}[id]||[2600,.14,.4,160];
    this.burst({f:k[0],len:k[1],v:k[2]},pos); this.tone({f:k[3],fe:42,len:k[1]*.7,v:k[2]*.8},pos);
    this.burst({f:700,len:k[1]*2.4,v:k[2]*.16,at:.05},pos);
  },
  boom(pos){this.burst({f:900,len:1.3,v:1.1,fe:.08},pos);this.tone({f:90,fe:28,len:.8,v:1},pos)},
  step(pos,v=.07){this.burst({f:650,len:.07,v},pos)},
  click(at=0,f=2600){this.burst({type:'bandpass',f,q:3,len:.045,v:.3,at})},
  reload(t){this.click(.1,1800);this.click(t*.55,2200);this.click(t*.88,3000)},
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
