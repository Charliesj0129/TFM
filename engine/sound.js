// 聲音只有三種用途：旁白、課堂訊號（抽籤、對錯）、可聽化（聲音＝某個物理量）。沒有背景音樂，因為無關的聲音會搶走注意力。
const SND=(()=>{
 let ac,master,muted=false,rate=1,el=new Audio(),src=null,timer;
 const start=()=>{if(!ac){ac=new (window.AudioContext||webkitAudioContext)();master=ac.createGain();master.connect(ac.destination)}ac.resume();master.gain.value=muted?0:1};
 const tone=(f,t=.12,g=.2,type='sine',at=0,f2)=>{if(!ac)return;const o=ac.createOscillator(),a=ac.createGain(),n=ac.currentTime+at;o.type=type;o.frequency.setValueAtTime(f,n);if(f2)o.frequency.exponentialRampToValueAtTime(f2,n+t);a.gain.setValueAtTime(0,n);a.gain.linearRampToValueAtTime(g,n+.004);a.gain.exponentialRampToValueAtTime(.0001,n+t);o.connect(a).connect(master);o.start(n);o.stop(n+t+.02)};
 const noise=(t,g,f,at=0)=>{if(!ac)return;const b=ac.createBuffer(1,ac.sampleRate*t,ac.sampleRate),d=b.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=(Math.random()*2-1)*(1-i/d.length)**3;const s=ac.createBufferSource(),q=ac.createBiquadFilter(),a=ac.createGain();s.buffer=b;q.type='bandpass';q.frequency.value=f;a.gain.value=g;s.connect(q).connect(a).connect(master);s.start(ac.currentTime+at)};
 const fx={click(){noise(.03,1.4,2400);noise(.05,1,700,.012)},shake(){for(let i=0;i<9;i++)noise(.04,.7,1500+Math.random()*1800,i*.085+Math.random()*.03)},pick(){tone(520,.1,.16,'triangle');tone(780,.16,.16,'triangle',.08)},
  ok(){tone(523,.14,.16,'triangle');tone(784,.26,.16,'triangle',.1)},no(){tone(220,.22,.16,'triangle',0,175)},tick(){tone(1100,.03,.06)},land(){[262,392,523,659].forEach((f,i)=>tone(f,.5,.11,'triangle',i*.07))}};
 const buzz=p=>{try{navigator.vibrate&&navigator.vibrate(p)}catch(e){}};
 // 可聽化：src() 回傳 [{rate 每秒幾粒, f 音高, g 音量, type}]，數量越多就越密
 const loop=()=>{if(src&&ac)for(const v of src()){let m=v.rate*.05;while(m>0){if(Math.random()<m)tone(v.f*(1+(Math.random()-.5)*.25),v.t||.07,v.g,v.type||'sine',Math.random()*.05);m--}}};
 // 旁白：先放預錄檔，沒有就用裝置語音，再沒有就照字數停留
 const speak=(o,signal)=>new Promise(res=>{let done=false,to;const text=o.v||o.t,fin=()=>{if(done)return;done=true;clearTimeout(to);el.onended=el.onerror=null;el.pause();try{speechSynthesis.cancel()}catch(e){}res()};signal.fin=fin;
  if(window.FAST)return setTimeout(fin,5);
  const wait=()=>{clearTimeout(to);to=setTimeout(fin,(600+text.length*190)/rate)};
  const dev=()=>{if(done)return;if(muted||!window.speechSynthesis||!speechSynthesis.getVoices().some(v=>/^zh/i.test(v.lang)))return wait();const u=new SpeechSynthesisUtterance(text);u.lang='zh-TW';u.rate=rate;u.onend=fin;u.onerror=wait;to=setTimeout(fin,3000+text.length*400);speechSynthesis.speak(u)};
  if(muted)return wait();if(!o.a)return dev();
  el.src=window.AUDIO?'data:audio/mpeg;base64,'+AUDIO[o.a]:'audio/'+o.a+'.mp3';el.playbackRate=rate;el.onended=()=>setTimeout(fin,180);el.onerror=dev;el.play().catch(e=>{if(!done&&e.name!=='AbortError')dev()})});
 return{start,fx,buzz,speak,sonify(f){src=f;clearInterval(timer);if(f)timer=setInterval(loop,50)},get muted(){return muted},mute(m){muted=m;if(master)master.gain.value=m?0:1;if(m)el.pause()},rate(r){rate=r;el.playbackRate=r}}
})();
