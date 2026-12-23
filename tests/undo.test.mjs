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
    if(tbl==='v_cf') return json(DB.cf||[]);
    if(tbl==='v_pipeline_awards') return json(DB.awards||[]);
    if(tbl==='tenders'){ const q=decodeURIComponent(url); if(q.includes('build_model=')) return json(DB.verdicts||[]); if(q.includes('raw->contracts')) return json(DB.contracts||[]); }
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
  await card.locator('[data-dcdrop]').click(); await pg.click('[data-why="Too big for us"]'); await pg.waitForTimeout(700);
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
  await pg.locator('[data-drop="2"]').click(); await pg.click('[data-why="Too big for us"]'); await pg.waitForTimeout(700); eq(row(2).stage,'not-pursuing','dropped');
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
  await pg.locator('[data-dc^="1|"] [data-dcdrop]').click(); await pg.click('[data-why="Too big for us"]'); await pg.waitForTimeout(700);
  await pg.evaluate(()=>{ UNDO.at-=601000; renderList(); }); await pg.waitForTimeout(700);
  eq(await pg.locator('#undoBar').count(),0,'bar gone'); await ctx.close(); });

// ---- 23 Dec 2026: Tammy's list. Invented notices throughout.
const T=(id,title,o={})=>({id,title,buyer_name:'Invented Council '+id,cls_category:'other',value_known:true,value_max:30000,value_min:null,buyer_type:'public',nation:'England',is_dps:false,published_date:add(-1),deadline_date:add(40),source_url:'https://example.com/'+id,description:'',...o});
await run('9 (a) every status can be changed or cleared, and Not bidding needs a reason and leaves the dashboard', async()=>{ DB=seed(); const {pg,errs,ctx}=await open('bids');
  for(const st of ['deciding','submitted','approved','won','lost','preparing']){ if(await pg.locator('select.pstage[data-pid="2"]').count()===0){ await pg.locator('[data-bv="'+(row(2).stage==='approved'?'frameworks':'archive')+'"]').click(); await pg.waitForTimeout(500); }
    await pg.locator('select.pstage[data-pid="2"]').selectOption(st); await pg.waitForTimeout(500); eq(row(2).stage,st,'changed to '+st); await pg.locator('[data-bv="live"]').click(); await pg.waitForTimeout(400); }
  const sel=pg.locator('select.pstage[data-pid="2"]'); await sel.selectOption('no-bid'); await pg.click('#whyNo'); eq(row(2).stage,'preparing','cancel keeps it'); eq(await sel.inputValue(),'preparing','dropdown put back');
  await sel.selectOption('no-bid'); await pg.fill('#whyText','Turnover test'); await pg.click('#whyGo'); await pg.waitForTimeout(600);
  eq([row(2).stage,row(2).feedback],['no-bid','Not bidding: Turnover test'],'saved with the reason'); eq(await pg.locator('select.pstage[data-pid="2"]').count(),0,'gone from live');
  await pg.evaluate(()=>setMode('today')); await pg.waitForTimeout(700); eq(await pg.locator('[data-dc^="2|"]').count(),0,'gone from Today'); eq(errs,[],'no page errors'); await ctx.close(); });

await run('10 (b) prescreen: flagged and not flagged', async()=>{ DB=seed(); const {pg,errs,ctx}=await open();
  const want={ yes:[T('1','Cyber security awareness training for staff'),T('2','Penetration testing 2027',{value_max:9000}),T('3','AI readiness workshops for managers',{value_known:false,value_max:null}),T('4','Leadership training programme',{cls_category:'education'}),
      T('5','Consultancy support for a digital strategy',{cls_category:'consulting'}),T('6','Data quality review',{value_max:4000,cls_category:'data_services'}),T('7','Information governance advisory service',{cls_category:'professional_services'}),T('8','Project management support',{cls_category:'consulting',value_max:240000}),T('10','Nature Investment Vehicle business plan',{cls_category:'consulting'}),T('9','Business support programme for start-ups',{value_known:false,value_max:null})],
    no:[T('20','Supply of City & Guilds training courses'),T('21','Structural engineering consultancy'),T('22','Clinical skills training',{cls_category:'healthcare'}),T('23','Grounds machinery'),T('24','Antivirus software licences'),T('25','Cyber security partner',{value_max:900000}),T('26','Independent programme evaluation',{cls_category:'consulting'}),T('27','Cyber review',{nation:'Scotland'}),T('28','Workshop refurbishment works')] };
  const got=await pg.evaluate(w=>({yes:w.yes.map(t=>[t.title,classify(t).bucket]),no:w.no.map(t=>[t.title,classify(t).bucket])}),want);
  got.yes.forEach(x=>eq(x[1],'primeable','should be flagged: '+x[0])); got.no.forEach(x=>{ if(x[1]==='primeable') throw new Error('should not be flagged: '+x[0]); }); eq(errs,[],'no page errors'); await ctx.close(); });

await run('11 (c) verdict shown, best first, not worth bidding folded away', async()=>{ DB=seed(); DB.cf=[T('a','Cyber review of schools',{deadline_date:add(60)}),T('b','Training for wardens',{deadline_date:add(30)}),T('c','Consultancy for a museum',{cls_category:'consulting',value_known:false,value_max:null,deadline_date:add(35)})];
  DB.verdicts=[{id:'a',build_core:JSON.stringify({v:'BID',why:['We can do all of it.','Short bid.'],what:'A cyber review <b>',value:'£30,000',deadline:'Fri 12 Feb',requirements:[{item:'Professional indemnity',asked:'£1m',held:'we hold £1m',result:'pass'},{item:'Two public references',asked:'2',held:'none yet',result:'fail'}],apply:'Email the form at https://example.com/apply',read:'Read from the notice and 1 document.'})},{id:'b',build_core:JSON.stringify({v:'NO',why:['Needs a licensed trainer.'],requirements:[]})}];
  const {pg,errs,ctx}=await open('shortlist'); const txt=await pg.locator('#list').innerText();
  eq(txt.indexOf('Cyber review of schools')<txt.indexOf('Consultancy for a museum'),true,'worth bidding first'); eq(txt.includes('Read and not worth bidding (1)'),true,'folded'); eq(txt.includes('VALUE NOT STATED'),true,'no value is marked, not dropped'); eq(txt.includes('Verdict: being read tonight'),true,'unread says so');
  await pg.locator('text=Why, requirements and how to apply').first().click(); const t2=await pg.locator('#list').innerText();
  for(const x of ['Worth bidding','A cyber review <b>','Fri 12 Feb','Professional indemnity: £1m','Two public references','https://example.com/apply','Read from the notice and 1 document.']) if(!t2.includes(x)) throw new Error('missing: '+x);
  await pg.screenshot({path:process.env.SHOT||'/tmp/verdict.png',fullPage:true});
  await pg.locator('select.slst[data-key="t-a"]').selectOption('no-bid'); await pg.click('[data-why="Cannot meet a requirement"]'); await pg.waitForTimeout(1500);
  eq([DB.pipeline.at(-1).stage,DB.pipeline.at(-1).feedback],['no-bid','Not bidding: Cannot meet a requirement'],'reason saved from New work'); eq(await pg.locator('.slt >> text=Cyber review of schools').count(),0,'off the list'); eq(errs,[],'no page errors'); await ctx.close(); });

await run('12 (d) award watch: every marked tender, winner and price, price taken from the contract when the award has none', async()=>{ DB=seed();
  DB.awards=[{pipeline_id:1,source:'find_a_tender',source_url:'https://example.com/aw1',published_date:add(-2),awards:[{id:'A1',suppliers:[{name:'Invented Winner Ltd'}]}]},{pipeline_id:3,source:'contracts_finder',source_url:'https://example.com/aw3',published_date:add(-5),awards:[{id:'1',value:{amount:12000},suppliers:[{name:'Other Winner Ltd'}]}]}];
  DB.contracts=[{source_url:'https://example.com/aw1',contracts:[{awardID:'A1',value:{amount:41000}}]}];
  const {pg,errs,ctx}=await open('bids'); await pg.locator('[data-bv="watching"]').click(); await pg.waitForTimeout(700); const txt=await pg.locator('#list').innerText();
  for(const x of ['Invented Winner Ltd · £41,000','Other Winner Ltd · £12,000','Invented Trust payroll check','No award notice yet. Checked every morning.']) if(!txt.includes(x)) throw new Error('missing: '+x+' in '+txt); eq(errs,[],'no page errors'); await ctx.close(); });
const CF=(id,title,buyer,type)=>({id,title,buyer_name:buyer,buyer_type:type,cls_category:'other',nation:'England',value_known:true,value_max:30000,published_date:add(-2),deadline_date:add(40),source_url:'https://example.com/'+id});
await run('Private buyers: shown, marked and split from public; paste route opens the checker', async()=>{ DB=seed();
  DB.cf=[CF('c1','Data quality workshops','Invented Borough Council','public'),CF('c2','Cyber awareness training','Invented Foods Ltd','private'),CF('c3','AI training','ANGLIAN WATER SERVICES LIMITED','public'),CF('c4','Leadership training','Invented National Grid Primary School','public'),CF('c6','Risk workshops','National Grid Electricity Transmission plc','public'),CF('c5','Catering','Invented Foods Ltd','private')];
  const {pg,errs,ctx}=await open('shortlist'); const has=async t=>(await pg.locator('#list').innerText()).includes(t);
  eq(await pg.locator('[data-slb]').allInnerTexts(),['All (5)','Public sector (2)','Private sector (3)'],'counts');
  await pg.click('[data-slb="private"]'); await pg.waitForTimeout(600);
  eq([await has('Cyber awareness training'),await has('AI training'),await has('Data quality workshops'),await has('Catering')],[true,true,false,false],'private list');
  eq((await pg.locator('.tag.amber').allInnerTexts()).filter(x=>x==='PRIVATE BUYER').length,3,'marked'); await pg.screenshot({path:'/tmp/priv.png'});
  await pg.click('[data-slb="public"]'); await pg.waitForTimeout(600); eq([await has('Data quality workshops'),await has('AI training')],[true,false],'public list');
  await pg.click('[data-slb="private"]'); await pg.waitForTimeout(600); await pg.click('#slPaste'); await pg.waitForTimeout(400); eq(await pg.locator('#chkText').count(),1,'checker open'); eq(errs,[],'no page errors'); await ctx.close(); });
await b.close();
