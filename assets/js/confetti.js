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
  const n=W<600?110:200,P=[];
  const burst=(ox,dir)=>{for(let i=0;i<n/2;i++){const a=(-90+dir*(25+Math.random()*35))*Math.PI/180,v=9+Math.random()*10;
    P.push({x:ox,y:H*.95,vx:Math.cos(a)*v,vy:Math.sin(a)*v*1.25,w:6+Math.random()*6,h:8+Math.random()*8,r:Math.random()*6,vr:(Math.random()-.5)*.35,t:Math.random()*6,c:cols[i%cols.length],s:Math.random()<.25})}};
  burst(W*.08,1);burst(W*.92,-1);
  const t0=performance.now();
  const f=now=>{
    const el=now-t0;x.clearRect(0,0,W,H);
    const fade=el>3200?Math.max(0,1-(el-3200)/1200):1;
    for(const p of P){p.vy+=.28;p.vx*=.985;p.vy*=.985;p.x+=p.vx+Math.sin(p.t)*.6;p.y+=p.vy;p.r+=p.vr;p.t+=.08;
      x.save();x.globalAlpha=fade;x.translate(p.x,p.y);x.rotate(p.r);x.fillStyle=p.c;
      if(p.s){x.beginPath();x.arc(0,0,p.w/2,0,7);x.fill()}else{x.scale(1,Math.cos(p.t));x.fillRect(-p.w/2,-p.h/2,p.w,p.h)}
      x.restore()}
    if(fade>0)requestAnimationFrame(f);else{c.remove();removeEventListener('resize',size)}
  };
  setTimeout(()=>requestAnimationFrame(f),250);
})();
