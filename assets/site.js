const catalogue=document.querySelector('#catalogue');
if(catalogue){
  const ids=['search','album','testament','book','characters','theme','sort'];
  const el=Object.fromEntries(ids.map(id=>[id,document.getElementById(id)]));
  const cards=[...catalogue.querySelectorAll('[data-song]')];
  const params=new URLSearchParams(location.search);
  for(const k of ids)if(params.has(k)&&[...el[k].options||[]].some(o=>o.value===params.get(k)))el[k].value=params.get(k);
  function filter(){
    const q=el.search.value.trim().toLowerCase();
    let n=0;
    for(const card of cards){
      const d=card.dataset;
      const show=(!q||q.split(/\s+/).every(word=>d.song.includes(word)))&&['album','testament','book','theme'].every(k=>!el[k].value||d[k]===el[k].value)&&(!el.characters.value||d.characters.split('|').includes(el.characters.value));
      card.hidden=!show;if(show)n++;
    }
    const ordered=[...cards];
    if(el.sort.value==='bible')ordered.sort((a,b)=>Number(a.dataset.order)-Number(b.dataset.order));
    if(el.sort.value==='title')ordered.sort((a,b)=>a.querySelector('h3').textContent.localeCompare(b.querySelector('h3').textContent));
    ordered.forEach(c=>catalogue.appendChild(c));
    document.querySelector('#count').textContent=n+' '+(n===1?'song':'songs');
    document.querySelector('#no-results').hidden=n!==0;
  }
  for(const k of ids)el[k].addEventListener(k==='search'?'input':'change',filter);
  document.querySelector('#clear-filters').addEventListener('click',()=>{for(const k of ids)el[k].value=k==='sort'?'collection':'';filter()});
  filter();
}
const copy=document.querySelector('#copy-link');if(copy)copy.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(location.href);copy.textContent='Link copied'}catch{const field=document.createElement('textarea');field.value=location.href;document.body.append(field);field.select();const ok=document.execCommand('copy');field.remove();copy.textContent=ok?'Link copied':'Copy the address from your browser'}});
