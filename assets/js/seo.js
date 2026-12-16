// SEO page animations: search demo, channel branches, chart, bars, ticks (all start when scrolled into view)
(()=>{const els=document.querySelectorAll('[data-sa]');if(!els.length)return;
const rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const wait=ms=>new Promise(r=>setTimeout(r,rm?0:ms));
const type=async(el,txt,sp)=>{if(rm){el.textContent=txt;return}for(let i=1;i<=txt.length;i++){el.textContent=txt.slice(0,i);await wait(sp)}};
const erase=async el=>{while(el.textContent.length){el.textContent=el.textContent.slice(0,-1);await wait(18)}};
const run={
 nm:el=>{el.querySelectorAll('.cnt').forEach(c=>{const to=+c.dataset.to;if(rm){c.textContent=to.toLocaleString('en-AU');return}const t0=performance.now()+250,D=1600;const f=t=>{const k=Math.min(Math.max((t-t0)/D,0),1),e=1-Math.pow(1-k,3);c.textContent=Math.round(to*e).toLocaleString('en-AU');if(k<1)requestAnimationFrame(f)};c.textContent='0';requestAnimationFrame(f)})},
 jr:el=>{const n=el.querySelector('.jr-n');if(!n)return;if(rm){n.textContent='90';return}const t0=performance.now()+200,D=2700;const f=t=>{const k=Math.min(Math.max((t-t0)/D,0),1);n.textContent=Math.max(1,Math.round(1+89*k));if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)},
 serp:async el=>{const s=el.querySelector('.sd-type');await wait(250);await type(s,s.dataset.text,70);await wait(350);
  const you=el.querySelector('.sd-you'),items=[...el.querySelectorAll('.sd-list li')];let p=4;
  while(p>0){await wait(520);const o=items.find(li=>li!==you&&+li.style.getPropertyValue('--p')===p-1);if(o)o.style.setProperty('--p',p);p--;you.style.setProperty('--p',p)}
  you.classList.add('top');await wait(450);el.classList.add('sa-ring')},
 ch:async el=>{const s=el.querySelector('.ch-type'),q=JSON.parse(s.dataset.q);await wait(300);await type(s,q[0],55);el.classList.add('sa-branch');
  if(rm)return;let k=0;for(;;){await wait(2400);await erase(s);k=(k+1)%q.length;await type(s,q[k],55)}}
};
const show=el=>{el.classList.add('sa-in');const f=run[el.dataset.sa];if(f)f(el)};
if(!('IntersectionObserver' in window)){els.forEach(show);return}
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){io.unobserve(e.target);show(e.target)}}),{threshold:0,rootMargin:'0px 0px -18% 0px'});
els.forEach(el=>io.observe(el))})();
