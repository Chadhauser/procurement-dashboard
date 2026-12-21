// Bid Radar undo test: fake Supabase in memory, invented records only.
// Run: node tests/undo.test.mjs (needs Playwright + Chrome). Fake Supabase, invented records only.
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)(process.env.PLAYWRIGHT_PATH||'playwright');
const FILE=''+new URL('../bid.html',import.meta.url).href+'';
const today=new Date(); const iso=d=>d.toISOString().slice(0,10); const add=n=>{const d=new Date(today);d.setDate(d.getDate()+n);return iso(d);};
function seed(){ return {
  pipeline:[
    {id:1,tender_id:'t1',title:'Invented Borough cleaning review',buyer:'Invented Borough Council',stage:'preparing',deadline:add(-3),next_date:null,next_action:null,submitted_on:null,updated_at:'2026-12-01'},
    {id:2,tender_id:'t2',title:'Invented Trust payroll check',buyer:'Invented NHS Trust',stage:'watching',deadline:add(20),next_date:add(1),next_action:'Ring the buyer',submitted_on:null,updated_at:'2026-12-02'},
    {id:3,tender_id:'t3',title:'Invented College data audit',buyer:'Invented College',stage:'not-pursuing',deadline:add(30),updated_at:'2026-11-01'}],
  prime_tracker:[{supplier_key:'acme',supplier_name:'Invented Prime Ltd',status:'contacted',follow_up_due:add(-1),contact_name:'A. Person'}],
  sys:[{id:'sr9',title:'Invented ERP replacement',buyer_name:'Invented County',stage:'tender',published_date:add(-1),deadline_date:add(15),system_kind:'ERP'}],
  nextId:10, allowDelete:true };}
let DB;
function filt(rows,url){ const u=new URL(url); for(const [k,v] of u.searchParams){ if(['select','order','limit','offset','on_conflict','or'].includes(k)) continue; const m=v.match(/^(eq|neq|lte)\.(.*)$/); if(!m) continue; const val=decodeURIComponent(m[2]);
  rows=rows.filter(r=>{ const x=r[k]==null?null:String(r[k]); if(m[1]==='eq') return x===val; if(m[1]==='neq') return x!==val; if(m[1]==='lte') return x!==null&&x<=val; }); } return rows; }
async function run(name,fn){ try{ await fn(); console.log('PASS',name);}catch(e){ console.log('FAIL',name,'-',e.message); process.exitCode=1; } }
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
async function open(mode){
  const ctx=await b.newContext({viewport:{width:390,height:844}}); const pg=await ctx.newPage();
  const errs=[]; pg.on('pageerror',e=>errs.push(e.message));
  await ctx.route('https://xeadalusejspxhqesisv.supabase.co/**', async route=>{
    const req=route.request(), url=req.url(), m=req.method(), path=new URL(url).pathname;
    const json=(o,s=200)=>route.fulfill({status:s,contentType:'application/json',body:JSON.stringify(o)});
    if(path.startsWith('/auth/')) return json({access_token:'x',refresh_token:'y'});
    const tbl=path.replace('/rest/v1/','');
    if(tbl==='pipeline'||tbl==='prime_tracker'){ const T=DB[tbl];
      if(m==='GET') return json(filt(T,url));
      if(m==='PATCH'){ const f=JSON.parse(req.postData()); filt(T,url).forEach(r=>Object.assign(r,f)); return route.fulfill({status:204,body:''}); }
      if(m==='POST'){ const f=JSON.parse(req.postData()); const r={id:DB.nextId++,...f}; T.push(r); return json([r],201); }
      if(m==='DELETE'){ if(!DB.allowDelete) return json([]); const hit=filt(T,url); DB[tbl]=T.filter(r=>!hit.includes(r)); return json(hit); } }
    if(tbl==='v_system_replacements') return json(DB.sys);
    return json([]);
  });
  await pg.addInitScript(()=>{ localStorage.setItem('sb_refresh','y'); localStorage.setItem('sb_email','test@example.com'); });
  await pg.goto(FILE); await pg.waitForTimeout(1200);
  if(mode){ await pg.evaluate(m=>setMode(m),mode); await pg.waitForTimeout(800); }
  return {pg,errs,ctx};
}
const row=id=>DB.pipeline.find(r=>r.id===id);
const eq=(a,b,msg)=>{ if(JSON.stringify(a)!==JSON.stringify(b)) throw new Error(msg+': got '+JSON.stringify(a)+' want '+JSON.stringify(b)); };

await run('1 Today: Not pursuing removes an overdue bid, Undo brings it back', async()=>{ DB=seed(); const {pg,errs,ctx}=await open();
  const card=pg.locator('[data-dc^="1|"]'); eq(await card.count(),1,'overdue card shown');
  await card.locator('[data-dcdrop]').click(); await pg.waitForTimeout(700);
  eq(row(1).stage,'not-pursuing','stage saved'); eq(await pg.locator('[data-dc^="1|"]').count(),0,'card gone from Today');
  eq((await pg.locator('#undoBar').innerText()).includes('Moved to Not pursuing: Invented Borough cleaning review'),true,'undo bar text');
  await pg.click('#undoBtn'); await pg.waitForTimeout(700);
  eq(row(1).stage,'preparing','stage restored'); eq(await pg.locator('[data-dc^="1|"]').count(),1,'card back'); eq(await pg.locator('#undoBar').count(),0,'bar cleared'); eq(errs,[],'no page errors'); await ctx.close(); });

await run('2 Today: Done clears a next date, Undo restores date and action', async()=>{ DB=seed(); const {pg,errs,ctx}=await open();
  await pg.locator('[data-dc="2|next_date"] [data-dcdone]').click(); await pg.waitForTimeout(700);
  eq([row(2).next_date,row(2).next_action],[null,null],'cleared');
  await pg.click('#undoBtn'); await pg.waitForTimeout(700);
  eq([row(2).next_date,row(2).next_action],[add(1),'Ring the buyer'],'restored'); eq(errs,[],'no page errors'); await ctx.close(); });

await run('3 Today: prime follow-up Not for us, Undo puts it back', async()=>{ DB=seed(); const {pg,errs,ctx}=await open();
  await pg.locator('[data-prdue="acme"] [data-prnot]').click(); await pg.waitForTimeout(700);
  eq([DB.prime_tracker[0].status,DB.prime_tracker[0].follow_up_due],['not for us',null],'saved'); eq(await pg.locator('[data-prdue="acme"]').count(),0,'gone');
  await pg.click('#undoBtn'); await pg.waitForTimeout(700);
  eq([DB.prime_tracker[0].status,DB.prime_tracker[0].follow_up_due],['contacted',add(-1)],'restored'); eq(await pg.locator('[data-prdue="acme"]').count(),1,'back'); eq(errs,[],'no page errors'); await ctx.close(); });

await run('4 Our bids: one-tap Not pursuing on a live row, Bring back from Archive', async()=>{ DB=seed(); const {pg,errs,ctx}=await open('bids');
  await pg.locator('[data-drop="2"]').click(); await pg.waitForTimeout(700); eq(row(2).stage,'not-pursuing','dropped');
  await pg.locator('[data-bv="archive"]').click(); await pg.waitForTimeout(700);
  eq(await pg.locator('[data-revive="2"]').count(),1,'Bring back shown in Archive'); await pg.locator('[data-revive="3"]').click(); await pg.waitForTimeout(700);
  eq(row(3).stage,'deciding','brought back'); eq(errs,[],'no page errors'); await ctx.close(); });

await run('5 Our bids: status dropdown change can be undone', async()=>{ DB=seed(); const {pg,errs,ctx}=await open('bids');
  await pg.locator('select.pstage[data-pid="1"]').selectOption('submitted'); await pg.waitForTimeout(700);
  eq(row(1).stage,'submitted','changed'); eq(row(1).submitted_on,iso(today),'date applied set');
  await pg.click('#undoBtn'); await pg.waitForTimeout(700);
  eq([row(1).stage,row(1).submitted_on],['preparing',null],'restored'); eq(errs,[],'no page errors'); await ctx.close(); });

await run('6 Track a lead then Undo removes it from Our bids', async()=>{ DB=seed(); const {pg,errs,ctx}=await open('systems');
  await pg.locator('[data-srtrack="sr9"]').click(); await pg.waitForTimeout(700);
  eq(DB.pipeline.length,4,'row added'); await pg.locator('text=Undo').click(); await pg.waitForTimeout(700);
  eq(DB.pipeline.length,3,'row removed'); eq(await pg.locator('[data-srtrack="sr9"]').innerText(),'+ Track as a lead','button reset'); eq(errs,[],'no page errors'); await ctx.close(); });

await run('7 Same, where the database refuses deletes: falls back to Not for us', async()=>{ DB=seed(); DB.allowDelete=false; const {pg,errs,ctx}=await open('systems');
  await pg.locator('[data-srtrack="sr9"]').click(); await pg.waitForTimeout(700); await pg.locator('text=Undo').click(); await pg.waitForTimeout(700);
  eq(DB.pipeline.at(-1).stage,'no-bid','marked Not for us, off the live list'); eq(errs,[],'no page errors'); await ctx.close(); });

await run('8 Undo bar expires after 10 minutes', async()=>{ DB=seed(); const {pg,errs,ctx}=await open();
  await pg.locator('[data-dc^="1|"] [data-dcdrop]').click(); await pg.waitForTimeout(700);
  await pg.evaluate(()=>{ UNDO.at-=601000; renderList(); }); await pg.waitForTimeout(700);
  eq(await pg.locator('#undoBar').count(),0,'bar gone'); await ctx.close(); });
await b.close();
