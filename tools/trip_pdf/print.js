// Packs the day blocks into A4 pages, numbers them, and prints the PDF.
const {chromium}=require('playwright');
(async()=>{const [,,src,out]=process.argv; const b=await chromium.launch(); const p=await b.newPage({viewport:{width:794,height:1123}});
await p.goto('file://'+src); await p.evaluate(()=>document.fonts.ready);
const info=await p.evaluate(()=>{const host=document.getElementById('legs'), log=[];
 for(const leg of [...host.children]){const kids=[...leg.children]; let pg,body; const mk=()=>{pg=document.createElement('section');pg.className='page pk';body=document.createElement('div');body.className='pb';pg.append(body);host.append(pg)};
  mk(); const head=kids.shift(); pg.prepend(head); pg.classList.add('first');
  for(const k of kids){body.append(k); if(body.scrollHeight>body.clientHeight+1){ if(body.children.length>1||pg.contains(head)){ const was=pg.classList.contains('tight'); pg.classList.add('tight'); if(body.scrollHeight>body.clientHeight+1){ if(!was)pg.classList.remove('tight'); k.remove(); mk(); body.append(k)} } } }
  leg.remove()}
 const pages=[...document.querySelectorAll('.page')];
 pages.forEach((q,i)=>{if(i){const f=document.createElement('footer');f.innerHTML='<span>Sulawesi, 4 week destination</span><span>'+(i+1)+'</span>';q.append(f)}
  const lim=q.getBoundingClientRect().bottom-(i?46:0); let low=0; q.querySelectorAll('article,table,p,ul,div.note,div.wa,h3').forEach(x=>{low=Math.max(low,x.getBoundingClientRect().bottom)}); let wide=0; q.querySelectorAll('td,p,h2,h3,li,b,span').forEach(x=>{if(x.closest('svg'))return; if(x.scrollWidth>x.clientWidth+2&&getComputedStyle(x).display!=='inline')wide++; if(x.getBoundingClientRect().right>q.getBoundingClientRect().right-30)wide++});
  if((q.classList.contains('pk')||i==pages.length-1)&&lim-low>150){const n=document.createElement('div');n.className='notes';n.innerHTML='<h4>Notes</h4>'+'<i></i>'.repeat(Math.floor((lim-low-66)/30));(q.querySelector('.pb')||q).append(n)}
  log.push((i+1)+' free '+Math.round(lim-low)+(wide?' WIDE '+wide:'')+' '+[...q.querySelectorAll('.dn')].map(x=>x.textContent).join(','))}); return log});
console.log(info.join('\n')); await p.pdf({path:out,width:'210mm',height:'297mm',printBackground:true,margin:{top:0,bottom:0,left:0,right:0},tagged:true,outline:true}); await b.close()})();
