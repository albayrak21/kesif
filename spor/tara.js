(()=>{const W=window;const slp=W.slp=ms=>new Promise(r=>setTimeout(r,ms));
const TRM={'ı':'i','İ':'i','ş':'s','Ş':'s','ğ':'g','Ğ':'g','ü':'u','Ü':'u','ö':'o','Ö':'o','ç':'c','Ç':'c','â':'a','î':'i'};
const nrm=W.nrm=s=>(s||'').replace(/[ıİşŞğĞüÜöÖçÇâî]/g,c=>TRM[c]).toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
const tl=W.tl=t=>{const x=(t||'').replace(/\D/g,'');return x.length==12?x.slice(2):x.length==11&&x[0]=='0'?x.slice(1):x};
const GEN=new Set('spor salonu merkezi merkez salon fitness center centre gym studio studyo kulubu kulup club sport sports tesisi tesisleri ve and pilates yoga the'.split(' '));W.AN='kesif_koc';W.IL='';
const bg=s=>{s=s.replace(/ /g,'');const r=[];for(let i=0;i<s.length-1;i++)r.push(s.slice(i,i+2));return r};
const dice=(a,b)=>{const A=bg(a),B=bg(b);if(!A.length||!B.length)return a==b?1:0;let n=0;const c=B.slice();for(const x of A){const i=c.indexOf(x);if(i>=0){n++;c.splice(i,1)}}return 2*n/(A.length+B.length)};
const oz=s=>nrm(s).split(' ').filter(x=>x&&!GEN.has(x)).join(' ');
const ben=(a,b)=>{const x=oz(a),y=oz(b);const t=dice(nrm(a),nrm(b));if(!x||!y)return Math.min(t,x==y?1:.45);let z=dice(x,y);const X=x.split(' '),Y=y.split(' ');const K=X.length<=Y.length?X:Y,L=K==X?Y:X;if(K.join('').length>3&&K.every(w=>L.includes(w)))z=Math.max(z,.85);return Math.max(z,t*.9)};
const mes=W.mes=(a,b,c,d)=>Math.round(111320*Math.hypot(a-c,(b-d)*Math.cos(a*Math.PI/180)));
const puan=(m,c)=>{const b=+ben(m.ad,c.ad).toFixed(2),d=c.lat?mes(c.lat,c.lng,m.lat,m.lng):99999,t=tl(m.telefon)&&tl(m.telefon)==tl(c.tel)?1:0;return{b,d,t,p:Math.round(t*50+b*60+(d<60?30:d<150?22:d<400?12:d<1000?4:d<3000?-5:-30))}};
const ftid=u=>(u.match(/!1s(0x[0-9a-f]+:0x[0-9a-f]+)/)||[])[1];
const DET=W.DET={},RES=W.RES={};W.HATA=[];W.DUR_TRAFIK=0;W.DUR3=0;
const sarRAF=f=>{const h=setInterval(()=>{try{const w=f.contentWindow;if(!w){clearInterval(h);return}if(w.location.href!='about:blank'&&!w.__r){w.__r=1;const e=w.setTimeout.bind(w);w.requestAnimationFrame=cb=>e(()=>cb(w.performance.now()),30);w.cancelAnimationFrame=i=>w.clearTimeout(i)}}catch(e){}if(!f.isConnected)clearInterval(h)},5)};
const ayr=(d,u)=>{const m=[...d.querySelectorAll('div[role=main]')].find(x=>x.querySelector('[data-item-id]'))||d;
 const g=s=>{const e=m.querySelector(s);return e?(e.getAttribute('aria-label')||e.innerText).trim():''};
 const h1=[...m.querySelectorAll('h1')].map(h=>h.innerText.trim()).filter(Boolean)[0]||'';
 const c=(u.match(/!3d(-?[\d.]+)!4d(-?[\d.]+)/)||u.match(/@(-?[\d.]+),(-?[\d.]+)/)||[]);
 const saat=[...m.querySelectorAll('table tr')].map(r=>r.innerText.replace(/\s+/g,' ').trim()).filter(x=>/^(Pazartesi|Salı|Çarşamba|Perşembe|Cuma|Cumartesi|Pazar)/.test(x));
 const sl=[...m.querySelectorAll('[aria-label]')].map(e=>e.getAttribute('aria-label')).find(a=>/Pazartesi/.test(a)&&/Salı/.test(a))||'';const t=m.innerText;
 return {ad:h1,kat:(m.querySelector('button[jsaction*="category"]')||{innerText:''}).innerText,adr:g('[data-item-id="address"]').replace(/^Adres: /,''),tel:g('[data-item-id^="phone"]').replace(/^Telefon: /,''),web:(m.querySelector('a[data-item-id="authority"]')||{}).href||'',lat:+c[1]||null,lng:+c[2]||null,durum:/Kalıcı olarak kapalı/.test(t)?'K':/Geçici olarak kapalı/.test(t)?'G':'',saat:saat.length?saat:sl,eng:[...m.querySelectorAll('[aria-label]')].map(e=>e.getAttribute('aria-label')).filter(a=>/tekerlekli/i.test(a)).slice(0,2)}};
const oku=W.oku=async(q,lat,lng)=>{const f=document.createElement('iframe');f.style.cssText='position:fixed;left:-3000px;top:0;width:900px;height:700px';
 f.src='/maps/search/'+encodeURIComponent(q)+(lat?`/@${lat},${lng},15z`:'')+'?hl=tr';document.body.appendChild(f);sarRAF(f);
 const bit=r=>{setTimeout(()=>f.remove(),2500);return r};const t0=Date.now();let d,u='';
 while(Date.now()-t0<15000){await slp(300);try{d=f.contentDocument;u=f.contentWindow.location.href}catch(e){return bit({hata:'cerceve',u})}
  if(!d||!d.body)continue;const bt=d.body.innerText;
  if(/\/sorry\//.test(u)||/olağan dışı trafik|unusual traffic/i.test(bt))return bit({hata:'TRAFIK'});
  const feed=d.querySelector('div[role=feed]'),h1=[...d.querySelectorAll('div[role=main] h1')].find(h=>h.innerText.trim()&&!/^(Sonuçlar|Results)/.test(h.innerText.trim()));
  if(/\/maps\/place\//.test(u)&&h1&&d.querySelector('[data-item-id]')){await slp(700);return bit({tip:'yer',u:f.contentWindow.location.href,d})}
  if(feed&&feed.querySelectorAll('a[href*="/maps/place/"]').length){await slp(500);return bit({tip:'liste',u,d})}
  if(/bulunamadı|bulamıyor|bulamadı|eşleşme yok/i.test(bt)&&Date.now()-t0>1200)return bit({tip:'yok',u,d});
  if(/\/maps\/place\//.test(u)&&!d.querySelector('[data-item-id]')&&/Yakınında/.test(bt)&&Date.now()-t0>6000)return bit({tip:'bina',u,d})}
 return bit({tip:'zaman',u,d})};
const adaylar=W.adaylar=r=>{if(r.tip=='yer'){const a=ayr(r.d,r.u),f=ftid(r.u);if(!f)return[];DET[f]=a;return[{f,h:r.u,ad:a.ad,lat:a.lat,lng:a.lng,tel:a.tel,k:a.kat,s:a.durum}]}
 if(r.tip!='liste')return[];const L=[];for(const a of r.d.querySelectorAll('div[role=feed] a[href*="/maps/place/"]')){const h=a.href,f=ftid(h),c=h.match(/!3d(-?[\d.]+)!4d(-?[\d.]+)/)||[];if(!f)continue;let k=a;while(k.parentElement&&k.parentElement.getAttribute('role')!='feed'&&k.parentElement.querySelectorAll('a[href*="/maps/place/"]').length==1)k=k.parentElement;const t=k.innerText;
  const ad=a.getAttribute('aria-label')||'';const sat=t.split('\n').map(x=>x.trim()).filter(Boolean);const ks=sat.find(x=>x!=ad&&!/^[\d,.()\s]+$/.test(x)&&!/yorum yok|Sponsorlu/i.test(x)&&!/^[\d,]+\s*\(/.test(x))||'';
  L.push({f,h,ad:ad.replace(/ · Ziyaret edilen bağlantı$/,''),lat:+c[1]||null,lng:+c[2]||null,tel:(t.match(/(?:\(0\d{3}\)|\b0\d{3})[ ]\d{3} \d{2} \d{2}/)||[''])[0],k:ks.split('·')[0].trim().slice(0,40),s:/Kalıcı olarak kapalı/.test(t)?'K':/Geçici olarak kapalı/.test(t)?'G':''})}return L};
const detay=W.detay=async c=>{if(DET[c.f])return DET[c.f];if(!c.h)return null;const f0=document.createElement('iframe');f0.style.cssText='position:fixed;left:-3000px;top:0;width:1300px;height:900px';f0.src=c.h+(c.h.includes('?')?'&':'?')+'hl=tr';document.body.appendChild(f0);sarRAF(f0);const t0=Date.now();
 try{while(Date.now()-t0<15000){await slp(400);const d=f0.contentDocument,u=f0.contentWindow.location.href;if(/\/sorry\//.test(u)){W.DUR_TRAFIK=1;return null}if(d&&d.body&&d.querySelector('[data-item-id]')){await slp(800);const a=ayr(d,c.h);DET[c.f]=a;return a}}}catch(e){}finally{f0.remove()}return null};
const sak=W.sak=()=>{try{localStorage.setItem(W.AN,JSON.stringify({RES,DET}))}catch(e){W.LSH=String(e)}};
const tara=async m=>{let C=[];const q=[];const yap=async s=>{let r=await oku(s,m.lat,m.lng);if(r.hata=='TRAFIK'){W.DUR_TRAFIK=1;throw'TRAFIK'}if(r.tip=='zaman')r=await oku(s,m.lat,m.lng);q.push(s+'>'+(r.tip||r.hata));for(const c of adaylar(r))if(!C.some(x=>x.f==c.f)){Object.assign(c,puan(m,c));C.push(c)}C.sort((a,b)=>b.p-a.p)};
 await yap(m.ad+(nrm(m.ad).includes(nrm(m.ilce))?'':' '+m.ilce));
 if((!C[0]||C[0].p<62)&&tl(m.telefon).length==10){const t=tl(m.telefon);await yap('0'+t.slice(0,3)+' '+t.slice(3,6)+' '+t.slice(6,8)+' '+t.slice(8))}
 if(!C[0]||C[0].p<62)await yap(m.ad);
 let det=null;if(C[0]&&C[0].p>=45)det=await detay(C[0])||await detay(C[0]);return{q,C:C.slice(0,6),ok:!!det}};
W.baslat=async url=>{const o=await(await fetch(url)).json();for(const g of o.gen||[])GEN.add(g);W.IL=o.il||'';W.AN='kesif_'+nrm(o.il||'koc');for(const i in RES)delete RES[i];for(const i in DET)delete DET[i];W.K=o.k.map(([id,ad,lat,lng,ilce,telefon],i)=>({i,id,ad,lat,lng,ilce,telefon}));W.ATLA=new Set(o.ok);
 try{const s=JSON.parse(localStorage.getItem(W.AN)||'null');if(s){for(const i in s.RES)if(!s.RES[i].q.some(x=>/>(zaman|cerceve)|^hata/.test(x)))RES[i]=s.RES[i];Object.assign(DET,s.DET)}}catch(e){}
 W.T3=Date.now();W.SIRA=W.K.filter(m=>!W.ATLA.has(m.id));for(let n=0;n<1;n++)setTimeout(()=>isci(n),n*1500);return[W.K.length,W.SIRA.length,Object.keys(RES).length]};
const isci=W.isci=async n=>{const S=W.SIRA;while(!W.DUR_TRAFIK&&!W.DUR3){const m=S.find(m=>!RES[m.id]&&!m.__b);if(!m){if(S.every(m=>RES[m.id]))break;await slp(1500);continue}
 m.__b=1;try{const r=await tara(m);m.__d=(m.__d||0)+1;if((r.q.some(x=>/>(zaman|cerceve)/.test(x))||!r.C.length)&&m.__d<3)m.__b=0;else{RES[m.id]=r;sak()}}catch(e){if(String(e)=='TRAFIK')break;m.__d=(m.__d||0)+1;if(m.__d>=3){W.HATA.push(m.i+' '+m.ad+': '+e);RES[m.id]={q:['hata'],C:[]}}else m.__b=0}await slp(4000)}};
W.dur=()=>({n:W.SIRA.filter(m=>RES[m.id]).length,top:W.SIRA.length,dk:+((Date.now()-W.T3)/60000).toFixed(1),zaman:W.SIRA.filter(m=>RES[m.id]&&RES[m.id].q.some(x=>/>(zaman|cerceve)|hata/.test(x))).map(m=>m.i),HATA:W.HATA,DUR_TRAFIK:W.DUR_TRAFIK,LSH:W.LSH});
W.bek=async()=>{const n=W.dur().n;await slp(30000);const d=W.dur();return[n,d.n,d.zaman.length,d.DUR_TRAFIK,d.dk].join(' ')};
W.DOK=(a,b)=>{const r={},d={};for(const m of W.K.slice(a,b)){const x=RES[m.id];if(!x)continue;r[m.id]=x.C.map(c=>[c.f,c.ad,c.lat,c.lng,c.tel,c.k,c.s,c.b,c.d,c.t,c.p]);for(const c of x.C)if(DET[c.f])d[c.f]=DET[c.f]}for(const f of W.EKF||[])if(DET[f])d[f]=DET[f];return JSON.stringify({il:W.IL,r,d}).replace(/`/g,"'").replace(/"/g,'`')};
W.EKD=async L=>{W.EKY=[];W.EKF=L.map(x=>x[0]);for(const[f,ad,lat,lng]of L){const c={f,h:`https://www.google.com/maps/place/${encodeURIComponent(ad)}/data=!4m6!3m5!1s${f}!8m2!3d${lat}!4d${lng}`};const a=await detay(c)||await detay(c);W.EKY.push(f+(a?' ok':' YOK'));sak()}W.EKY.push('bitti')};
})();
