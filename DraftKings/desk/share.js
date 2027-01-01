// ==== Every screenshot reaches every device right away, before it's saved too
// shots/<id> = one screenshot read that still has to be checked. It opens on every device, and saving or canceling it anywhere closes it everywhere
let SHA='',SHS=0,SHP=[];const shId=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,10);
function shOpen(z){openRev(z.v.L||[],z.v.W||null,z.v.note||'',z.v.PR||[]);SHA=z.id}
function shOut(L,W,note,PR){openRev(L,W,note,PR);if(!db)return;const id=shId(),json=JSON.stringify({L,W,note,PR});SHA=id;SHS=0;if(json.length<2e5)db.doc('shots/'+id).set({at:Date.now(),json}).catch(e=>{console.error(e);toast('This one didn\'t reach your other devices yet. Save it here and it will.')})}
function shEnd(){if(!SHA||!db){SHA='';return}const id=SHA;SHA='';SHS=0;SHP=SHP.filter(z=>z.id!==id);db.doc('shots/'+id).delete().catch(console.error)}
// don't cover something you're in the middle of: it waits until that closes
function shCheck(){if(!$('revs').hidden||!ready||!SHP.length)return;shOpen(SHP[0]);SHS=1;toast('A screenshot is ready to check.')}
// Bitcoin lists, prop rankings, Quick and Compare: one shared copy each, used once per device
const SHK={get(k){try{return+localStorage.getItem('desk-sh-'+k)||0}catch(e){return 0}},set(k,v){try{localStorage.setItem('desk-sh-'+k,v)}catch(e){}}};
function shPut(k,v){if(!db)return;const at=Date.now(),json=JSON.stringify(v);SHK.set(k,at);SHM[k]=at;if(json.length<2e5)db.doc('scan/'+k).set({at,json}).catch(console.error)}const SHM={};
function shGot(k,f,every){db.doc('scan/'+k).onSnapshot(d=>{if(!d.exists)return;const v=d.data();if(!v.at||v.at===SHM[k]||!every&&v.at<=SHK.get(k)||Date.now()-v.at>432e5)return;SHM[k]=v.at;SHK.set(k,v.at);try{f(JSON.parse(v.json),v.at)}catch(e){console.error(e)}},console.error)}
function shStart(){db.collection('shots').onSnapshot(q=>{const old=[];SHP=q.docs.map(d=>{const v=d.data();try{return{id:d.id,at:v.at,v:JSON.parse(v.json)}}catch(e){return null}}).filter(z=>z&&(Date.now()-z.at<432e5||(old.push(z.id),0))).sort((a,b)=>a.at-b.at);for(const i of old)if(i!==SHA)db.doc('shots/'+i).delete().catch(()=>{});
  if(SHA){if(SHP.some(z=>z.id===SHA))SHS=1;else if(SHS){SHA='';SHS=0;closeRev();toast('Done on your other device.')}}setTimeout(shCheck,400)},console.error);
 shGot('props',(v,at)=>{const go=n=>{if(!R.length&&n<40){setTimeout(()=>go(n+1),1500);return}psGot(v.out||[],v.bad||0,1)};go(0)},1);shGot('quick',p=>{toQuick(p);toast('Promo filled in from your other device.')});shGot('cmp',P=>{const n=cAdd(P);if(n)toast(`Added ${n} to Compare from your other device.`)})}
