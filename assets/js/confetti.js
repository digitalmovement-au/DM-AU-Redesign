(()=>{
  if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  const c=document.createElement('canvas');
  c.setAttribute('aria-hidden','true');
  c.style.cssText='position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:9999';
  document.body.appendChild(c);
  const x=c.getContext('2d'),dpr=Math.min(devicePixelRatio||1,2);
  let W,H;
  const size=()=>{W=innerWidth;H=innerHeight;c.width=W*dpr;c.height=H*dpr;x.setTransform(dpr,0,0,dpr,0,0)};
  size();addEventListener('resize',size);
  const cols=['#f45ba8','#b8137a','#c41262','#9b1696','#ffd166','#ffffff','#7cc6ff'];
  const mob=W<600,P=[];
  const mk=(o)=>Object.assign({w:6+Math.random()*6,h:8+Math.random()*8,r:Math.random()*6,vr:(Math.random()-.5)*.3,t:Math.random()*6,c:cols[(Math.random()*cols.length)|0],s:Math.random()<.25,g:.28,drag:.985},o);
  // opening bursts from both bottom corners, in three waves
  const burst=(ox,dir,k)=>{for(let i=0;i<k;i++){const a=(-90+dir*(20+Math.random()*40))*Math.PI/180,v=10+Math.random()*11;
    P.push(mk({x:ox,y:H*.98,vx:Math.cos(a)*v,vy:Math.sin(a)*v*1.25}))}};
  const k=mob?60:110;
  const wave=()=>{burst(W*.06,1,k);burst(W*.94,-1,k)};
  // gentle shower that keeps falling from the top
  const rain=()=>P.push(mk({x:Math.random()*W,y:-20,vx:(Math.random()-.5)*1.2,vy:1.2+Math.random()*1.6,g:.012,drag:.995,w:5+Math.random()*5,h:7+Math.random()*7}));
  const maxRain=mob?28:55;let raining=0,acc=0,last=0;
  const f=now=>{
    const dt=last?Math.min(now-last,50):16;last=now;
    if(raining){acc+=dt;const every=4200/maxRain;while(acc>every){acc-=every;if(P.length<maxRain+20)rain()}}
    x.clearRect(0,0,W,H);
    for(let i=P.length-1;i>=0;i--){const p=P[i];
      p.vy+=p.g;p.vx*=p.drag;p.vy*=p.drag;if(p.vy>3.2&&p.g<.1)p.vy=3.2;
      p.x+=p.vx+Math.sin(p.t)*.6;p.y+=p.vy;p.r+=p.vr;p.t+=.06;
      if(p.y>H+30||p.x<-40||p.x>W+40){P.splice(i,1);continue}
      x.save();x.translate(p.x,p.y);x.rotate(p.r);x.fillStyle=p.c;
      if(p.s){x.beginPath();x.arc(0,0,p.w/2,0,7);x.fill()}else{x.scale(1,Math.cos(p.t));x.fillRect(-p.w/2,-p.h/2,p.w,p.h)}
      x.restore()}
    requestAnimationFrame(f);
  };
  setTimeout(()=>{wave();requestAnimationFrame(f)},250);
  setTimeout(wave,1100);
  setTimeout(wave,2000);
  setTimeout(()=>{raining=1},1600);
  document.addEventListener('visibilitychange',()=>{last=0});
})();
