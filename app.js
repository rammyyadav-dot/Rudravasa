const all=s=>[...document.querySelectorAll(s)],one=s=>document.querySelector(s),modal=one('dialog')
all('[data-open]').forEach(b=>b.onclick=()=>modal.showModal())
all('.quote').forEach(form=>{
 const message=()=>[document.body.dataset.trip,...Array.from(new FormData(form),([k,v])=>k+' – '+(v||'Flexible')),'Please confirm availability, inclusions and price.'].join('\n')
 form.oninput=()=>all('.quote').filter(f=>f!==form).forEach(f=>{for(const [k,v] of new FormData(form))f.elements[k].value=v})
 form.onsubmit=e=>{e.preventDefault();window.open('https://wa.me/'+document.body.dataset.phone+'?text='+encodeURIComponent(message()),'_blank','noopener')}
 form.querySelector('[data-save]').onclick=()=>{let a=document.createElement('a');a.download='Rudravasa-brief.txt';a.href='data:text/plain;charset=utf-8,'+encodeURIComponent(message());a.click()}
})
all('.tabs button').forEach((b,i)=>b.onclick=()=>{all('.tabs button').forEach(x=>x.classList.toggle('active',x===b));all('.panel').forEach((x,j)=>x.hidden=j!==i)})
if(one('.finder')){
 let faith=''
 function filter(){
 let count=0
 all('.card').forEach(c=>{let d=c.dataset;c.hidden=!!((faith&&d.faith!==faith)||(one('#gate').value&&one('#gate').value!==d.gate)||(one('#length').value&&one('#length').value!==d.length));if(!c.hidden)count++})
 one('#empty').hidden=!!count
 }
 all('.filters button').forEach(b=>b.onclick=()=>{faith=b.value;all('.filters button').forEach(x=>x.classList.toggle('active',x===b));filter()})
 one('.finder').onsubmit=e=>{e.preventDefault();filter();one('#circuits').scrollIntoView()}
 one('#reset').onclick=()=>{one('.finder').reset();one('.filters button').click()}
}
