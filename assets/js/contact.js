// Contact page: multi-step proposal form
(()=>{const f=document.querySelector('form.ms');if(!f)return;
const steps=[...f.querySelectorAll('.ms-step')],prog=[...f.querySelectorAll('.ms-prog li')],bar=f.querySelector('.ms-bar i'),cnt=f.querySelector('.ms-count b'),back=f.querySelector('.ms-back'),next=f.querySelector('.ms-next'),sub=f.querySelector('.ms-submit');let i=0;
const show=n=>{i=n;steps.forEach((s,k)=>s.classList.toggle('on',k===i));prog.forEach((p,k)=>{p.classList.toggle('on',k===i);p.classList.toggle('done',k<i)});bar.style.transform=`scaleX(${(i+1)/steps.length})`;cnt.textContent=i+1;f.classList.toggle('first',i===0);f.classList.toggle('last',i===steps.length-1)};
const valid=s=>{let ok=true;if(s.dataset.step==='1')ok=!!s.querySelector('input[name=services]:checked');
 s.querySelectorAll('input[required],select[required],textarea[required]').forEach(el=>{if(el.type==='radio'){if(!s.querySelector(`input[name="${el.name}"]:checked`))ok=false}else if(!el.checkValidity()){ok=false;el.closest('.ms-f')&&el.closest('.ms-f').classList.add('bad')}});
 s.classList.toggle('err',!ok);return ok};
f.addEventListener('input',e=>{const l=e.target.closest('.ms-f');if(l&&e.target.checkValidity())l.classList.remove('bad');const s=e.target.closest('.ms-step');if(s&&s.classList.contains('err'))valid(s)});
next.addEventListener('click',()=>{if(!valid(steps[i]))return;show(i+1);f.scrollIntoView({behavior:'smooth',block:'nearest'})});
back.addEventListener('click',()=>show(Math.max(0,i-1)));
f.addEventListener('submit',e=>{e.preventDefault();e.stopImmediatePropagation();if(!valid(steps[i]))return;f.classList.add('done');const d=f.querySelector('.ms-done');d&&d.focus()},true);
show(0)})();
