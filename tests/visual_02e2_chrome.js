// Synthetic visual test attempt; SPKI exception did not establish browser trust.
const {spawn}=require('child_process'), fs=require('fs'), os=require('os'), path=require('path');
const pin=process.argv[2], chrome='C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const wait=ms=>new Promise(r=>setTimeout(r,ms));
async function run(width){
 const profile=fs.mkdtempSync(path.join(os.tmpdir(),'samee-chrome-'));
 const debugPort=30000+Math.floor(Math.random()*20000);
 const proc=spawn(chrome,['--headless=new','--disable-gpu','--no-sandbox','--disable-extensions',`--remote-debugging-port=${debugPort}`,`--user-data-dir=${profile}`,`--ignore-certificate-errors-spki-list=${pin}`,'about:blank'],{stdio:'ignore'});
 let ws;
 try{
  let targets; for(let i=0;i<80;i++){try{targets=await (await fetch(`http://127.0.0.1:${debugPort}/json/list`)).json();if(targets.some(t=>t.type==='page'))break}catch{}await wait(100)}
  ws=new WebSocket(targets.find(t=>t.type==='page').webSocketDebuggerUrl); await new Promise((resolve,reject)=>{ws.onopen=resolve;ws.onerror=reject});
  let n=0,pending=new Map();ws.onmessage=async e=>{const msg=JSON.parse(e.data);if(msg.id&&pending.has(msg.id)){const [resolve,reject]=pending.get(msg.id);pending.delete(msg.id);msg.error?reject(Error(msg.error.message)):resolve(msg.result)}else if(msg.method==='Page.javascriptDialogOpening'){await call('Page.handleJavaScriptDialog',{accept:true})}};
  function call(method,params={}){return new Promise((resolve,reject)=>{const id=++n;pending.set(id,[resolve,reject]);ws.send(JSON.stringify({id,method,params}))})}
  async function evaluate(expression){const v=await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(v.exceptionDetails)throw Error(v.exceptionDetails.exception?.description||v.exceptionDetails.text);return v.result.value}
  async function navigate(url){await call('Page.navigate',{url});await wait(1800)}
  async function shot(label){const r=await call('Page.captureScreenshot',{format:'png'});fs.writeFileSync(`docs/evidencias_02e2/${width}-${label}.png`,Buffer.from(r.data,'base64'))}
  async function check(expr,label){if(!await evaluate(expr))throw Error(label)}
  await call('Page.enable');await call('Runtime.enable');await call('Emulation.setDeviceMetricsOverride',{width,height:1000,deviceScaleFactor:1,mobile:false});
  await navigate('http://127.0.0.1:18000/medidores/m1');
  await evaluate("document.querySelector('[data-tab=configuracion]').click()");
  await check("!!document.querySelector('a[href=\"https://127.0.0.1:18443\"]')",'enlace HTTPS');
  await evaluate("document.querySelector('a[href=\"https://127.0.0.1:18443\"]').click()");await wait(1800);
  console.log('access',await evaluate('location.href+" "+document.documentElement.outerHTML.slice(0,500)'));
  await check("location.protocol==='https:' && !!document.querySelector('#login-form')",'pantalla de acceso');await shot('acceso');
  await call('Input.dispatchKeyEvent',{type:'keyDown',key:'Tab',code:'Tab',windowsVirtualKeyCode:9});await call('Input.dispatchKeyEvent',{type:'keyUp',key:'Tab',code:'Tab',windowsVirtualKeyCode:9});
  const keyboard=await evaluate("document.activeElement.tagName==='INPUT'");
  await evaluate("document.querySelector('#login-form [name=username]').value='visual-test';document.querySelector('#login-form [name=password]').value='temporary-synthetic-password';document.querySelector('#login-form').requestSubmit()");await wait(1800);
  await check("!document.querySelector('#main').hidden && document.querySelector('#meters').innerText.includes('Original')",'listado');
  await evaluate("document.querySelector('#meters button').click()");await wait(700);
  await check("!document.querySelector('#edit').hidden",'formulario');await shot('formulario');
  await evaluate("for(const [k,v] of Object.entries({name:'Apartamento 101',location:'Primer piso',description:'Medidor sintético',reference:'AP-101'}))document.querySelector('#edit').elements[k].value=v;document.querySelector('#edit').requestSubmit()");await wait(1800);
  await check("document.querySelector('#message').innerText.includes('guardados')",'guardado');
  await navigate('http://127.0.0.1:18000/');await wait(1500);await check("document.body.innerText.includes('Apartamento 101')",'nombre proyectado');await shot('dashboard');
  await navigate('https://127.0.0.1:18443/');
  // Refresh loses the in-memory CSRF token; authenticate again.
  await evaluate("document.querySelector('#login-form [name=username]').value='visual-test';document.querySelector('#login-form [name=password]').value='temporary-synthetic-password';document.querySelector('#login-form').requestSubmit()");await wait(1400);
  await evaluate("document.querySelector('#meters button').click()");await wait(500);await evaluate("document.querySelector('#cancel').click()");await check("document.querySelector('#edit').hidden",'cancelar');
  await evaluate("document.querySelector('#meters button').click()");await wait(500);await evaluate("document.querySelector('#reset').click()");await wait(1400);await check("document.querySelector('#message').innerText.includes('restaurados')",'restaurar');
  await evaluate("document.querySelector('#logout').click()");await wait(500);await check("!document.querySelector('#login').hidden",'cerrar sesión');
  const overflow=await evaluate('document.documentElement.scrollWidth>innerWidth');
  console.log(JSON.stringify({width,keyboard,overflow,login:true,list:true,edit:true,save:true,cancel:true,reset:true,logout:true,dashboard:true}));
 }finally{if(ws)ws.close();proc.kill();await wait(500)}
}
(async()=>{fs.mkdirSync('docs/evidencias_02e2',{recursive:true});for(const w of [390,1366,1920])await run(w)})().catch(e=>{console.error(e);process.exitCode=1});
