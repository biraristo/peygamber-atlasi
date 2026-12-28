// node cek.js url önek genişlik y1,y2..  [js]
const {spawn}=require('child_process'),fs=require('fs'),os=require('os');const [,,u,on,W0,ys,js]=process.argv,W=+W0,port=9400+Math.floor(Math.random()*500);
const p=spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',['--headless=new','--disable-gpu','--hide-scrollbars','--remote-debugging-port='+port,'--user-data-dir='+fs.mkdtempSync(os.tmpdir()+'/c'),'about:blank'],{stdio:'ignore'});
setTimeout(()=>{console.log('TIMEOUT');p.kill();process.exit(1)},50000);
(async()=>{let t;for(let i=0;i<40&&!t;i++){await new Promise(r=>setTimeout(r,300));try{t=(await(await fetch(`http://127.0.0.1:${port}/json`)).json()).find(x=>x.type=='page')}catch{}}
const w=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>w.onopen=r);let n=0,cb={},err=[];w.onmessage=m=>{m=JSON.parse(m.data);if(m.id)cb[m.id](m.result);else if(m.method=='Runtime.exceptionThrown')err.push(m.params.exceptionDetails.exception?.description)};
const c=(m,q={})=>new Promise(r=>{cb[++n]=r;w.send(JSON.stringify({id:n,method:m,params:q}))}),ev=async e=>(await c('Runtime.evaluate',{expression:e,returnByValue:true,awaitPromise:true})).result?.value;
await c('Runtime.enable');await c('Page.enable');const H=W<500?844:800;await c('Emulation.setDeviceMetricsOverride',{width:W,height:H,deviceScaleFactor:1,mobile:W<500});await c('Page.navigate',{url:u});await new Promise(r=>setTimeout(r,6000));
console.log(on,W,'tasma',await ev('document.documentElement.scrollWidth-innerWidth'),'boy',await ev('document.documentElement.scrollHeight'),'yazi',await ev('[...document.fonts].filter(f=>f.status=="loaded").map(f=>f.family).filter((x,i,a)=>a.indexOf(x)==i).join()'));
if(js)console.log(JSON.stringify(await ev(js)));
let i=0;for(const y of ys.split(',')){await ev(`window.scrollTo({top:${y},behavior:'instant'})`);await new Promise(r=>setTimeout(r,2300));const s=await c('Page.captureScreenshot',{});fs.writeFileSync(`${on}-${W}-${i++}.png`,Buffer.from(s.data,'base64'))}
console.log('hata',err);p.kill();process.exit()})()
