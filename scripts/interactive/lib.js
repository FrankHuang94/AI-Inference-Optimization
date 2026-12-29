const $=i=>document.getElementById(i),col=v=>`var(--${v})`,esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const fmt=(x,d=0)=>x.toLocaleString('en-US',{maximumFractionDigits:d,minimumFractionDigits:0});
const sig=x=>x>=100?fmt(x):x>=10?fmt(x,1):x>=1?fmt(x,2):x>=.01?fmt(x,3):x.toExponential(1);
/* A small line chart. o = {x:{min,max,log,ticks,f,label}, y:{...}, lines:[{pts,c,dash,label}], dots:[{x,y,c,t,left}], v:[{x,t}], areas:[{x0,x1,c}]} */
function plot(id,o){const W=460,H=300,L=54,R=446,T=14,B=246;const sc=(a,p,q)=>v=>{const k=a.log?Math.log10(v/a.min)/Math.log10(a.max/a.min):(v-a.min)/(a.max-a.min);return p+Math.max(-.02,Math.min(1.02,k))*(q-p)};
const x=sc(o.x,L,R),y=sc(o.y,B,T);let h='';(o.areas||[]).forEach(a=>h+=`<rect x="${x(a.x0)}" y="${T}" width="${x(a.x1)-x(a.x0)}" height="${B-T}" fill="${col(a.c)}" opacity=".1"/>`);
o.y.ticks.forEach(v=>h+=`<line x1="${L}" x2="${R}" y1="${y(v)}" y2="${y(v)}" stroke="${col('grid')}"/><text x="${L-6}" y="${y(v)+4}" text-anchor="end" font-size="11.5" fill="${col('ink2')}">${o.y.f(v)}</text>`);
o.x.ticks.forEach(v=>h+=`<text x="${x(v)}" y="${B+17}" text-anchor="middle" font-size="11.5" fill="${col('ink2')}">${o.x.f(v)}</text>`);
h+=`<text x="${(L+R)/2}" y="${B+38}" text-anchor="middle" font-size="12.5" fill="${col('ink2')}">${o.x.label}</text>`;
(o.v||[]).forEach(q=>h+=`<line x1="${x(q.x)}" x2="${x(q.x)}" y1="${T}" y2="${B}" stroke="${col('ink2')}" stroke-width="1.5" stroke-dasharray="6 4"/><text x="${x(q.x)+(q.left?-6:6)}" y="${T+12}" text-anchor="${q.left?'end':'start'}" font-size="11.5" fill="${col('ink2')}">${q.t}</text>`);
o.lines.forEach(s=>{h+=`<path d="${s.pts.map((p,i)=>(i?'L':'M')+x(p[0]).toFixed(1)+','+y(p[1]).toFixed(1)).join('')}" fill="none" stroke="${col(s.c)}" stroke-width="2.2" ${s.dash?'stroke-dasharray="3 5" stroke-linecap="round"':''}/>`;
if(s.label){const e=s.at||s.pts[s.pts.length-1];h+=`<text x="${x(e[0])+(s.dx||0)}" y="${y(e[1])+(s.dy||-8)}" text-anchor="${s.anchor||'end'}" font-size="12" fill="${col('ink')}">${s.label}</text>`}});
(o.dots||[]).forEach(d=>h+=`<circle cx="${x(d.x)}" cy="${y(d.y)}" r="6" fill="${col(d.c)}" stroke="${col('bg')}" stroke-width="2"/>`+(d.t?`<text x="${x(d.x)+(d.left?-10:10)}" y="${y(d.y)+(d.dy||-9)}" text-anchor="${d.left?'end':'start'}" font-size="12.5" font-weight="700" fill="${col('ink')}">${d.t}</text>`:''));
$(id).innerHTML=h}
