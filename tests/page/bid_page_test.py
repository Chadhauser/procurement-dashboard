import json,threading,functools,http.server,sys,datetime as D,urllib.parse as U,time
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8769),functools.partial(H,directory='/home/claude/procurement-dashboard')); threading.Thread(target=srv.serve_forever,daemon=True).start()
now=D.datetime.now(D.timezone.utc); d=lambda n:(now+D.timedelta(days=n)).strftime('%Y-%m-%dT12:00:00+00:00'); day=lambda n:d(n)[:10]
T=[];V={}
def ten(i,title,val=40000,v='MAYBE',why=None,buyer=None,pub=-20,due=40):
    T.append(dict(id=f'00000000-0000-0000-0000-{i:012d}',source='cf',notice_id=str(i),title=title,buyer_name=buyer or f'Invented Council {i}',cls_category='consulting',value_min=val,value_max=val,deadline_date=d(due),published_date=d(pub),source_url=f'https://x.example/{i}',nation='England',is_local=False,buyer_type='public',value_known=val is not None,is_dps=False,description='',category='services'))
    if v: V[T[-1]['id']]=dict(v=v,why=why or ['We can do this ourselves.','It is scored on quality.'],what='x',value='£1',deadline='d',requirements=[],apply='email',read='r',at=day(0))
for i in range(1,46): ten(i,f'Project management support lot number {i}',pub=-2 if i<26 else -20)
ten(50,'Contract management for waste analysis',v='NO',why=['The core work is outside what we do.'])
V[T[-1]['id']]['missing']=['Building architect']
ten(51,'Data migration advice',val=250000); V[T[-1]['id']]['missing']=['Building architect','Systems architecture']
ten(52,'Cyber security training',val=83333.33,v='BID',why=['\n<parameter name="why">We do this work.','<item>One point.</item>\n<item>Two point.</item></why> <parameter name="requirements">[]'])
ten(53,'SCC - CM - Social Care Case Management Consultancy Services (LiquidLogic)',val=83333.33,buyer='Mudford Council'); ten(54,'SCC - CM - Social Care Case Management Consultancy (LiquidLogic)',val=83333.33,buyer='Mudford Council')
PM=[]
for i,(t,v) in enumerate([('Counter uncrewed training and project management','NO'),('Internal audit early talk','MAYBE')]):
    PM.append(dict(id=f'11111111-0000-0000-0000-{i:012d}',source='fts',notice_id='p',title=t,description='',buyer_name='Invented Ministry',value_min=None,value_max=None,published_date=d(-3),source_url='https://x.example/p',nation='England',is_local=False,buyer_type='public',main_category='services',notice_type='UK2',respond_by=d(6),how_to_respond=None)); V[PM[-1]['id']]=dict(v=v,why=['Because.'],at=day(0))
def bid(i,title,stage,**k): return dict(dict(id=f'b{i}',tender_id=f'manual-{i}',title=title,buyer='Invented Body',value_text='£95,000',source_url=None,deadline=None,stage=stage,notes=None,entity='Edwards Bros',portal=None,reference=None,submitted_on=None,contract_value=None,calloffs=None,next_action=None,next_date=None,updated_at=d(-20),ocid=None,feedback=None,buyer_contact=None,clarify_date=None,sub_quote_date=None,signoff_date=None,subs=None,checklist={}),**k)
P=[bid(1,'Farm decision tool','submitted',deadline=day(-31)),bid(2,'Dynamic market','preparing'),bid(3,'Audit list','submitted',submitted_on=day(-5)),bid(4,'Old tender','no-bid',notes='Too big'),bid(5,'Segmentation tool','lost'),bid(6,'Mediation','not-pursuing')]
J=[dict(id='j1',updated_at=d(0),job=dict(bid='b1',ask='we did not win this. on 5 Jan I will email',status='done',headline='Tender was not won.',body='x',kind='other',asked_at=d(0),done_at=d(0),title='Farm decision tool',seen=True))]
AH=[dict(notice_id='n1',url='https://x.example/a',buyer='Heritage Body',title='Provision of independent financial monitoring and reporting advice for the regional grants programme across England',value=20000,end_date=day(90),supplier_name='X Ltd',service_line='Finance / audit',is_local=False)]
DESK=[dict(id='offer-contracts-1', kind='reply', business='contracts', decision=None, decided_at=None, body=dict(offer=True, buyer='Contracts', result='An invented result.', speed='By the day we agree.', included=['One thing', 'Two things', 'Three things'], you_do='Send the records once.', guarantee='Our own invented promise.', line="Reply yes and I'll send the plan.", price='', held=None)),dict(id='question-1',kind='question',business='hedgerow',body=dict(title='What does it sell?',why='w',ask='a'),answer=None),dict(id='listing-glebe-a',kind='listing',business='glebe',decision=None,body=dict(name='A county register',users='Councils',cost='c',rule='r',how='form',link='https://x.example',place=0,entry=dict(text='words',answers=['Business: Edwards Bros'])))]
patches=[];unk=set()
def route(rt):
    r=rt.request;u=U.unquote(r.url);p=u.split('/rest/v1/')[-1].split('?')[0]
    if '/auth/' in u: return rt.fulfill(json=dict(access_token='t',refresh_token='r',user=dict(email='x@example.org')))
    if p=='pipeline':
        if r.method=='PATCH':
            b=json.loads(r.post_data);i=u.split('id=eq.')[1].split('&')[0];patches.append((i,b));[x.update(b) for x in P if x['id']==i];return rt.fulfill(status=204,body='')
        if r.method=='POST':
            b=json.loads(r.post_data);b['id']='n%d'%len(P);P.append(bid(99,'x','x')|b);patches.append(('new',b));return rt.fulfill(json=[b])
        if 'tender_id=like.queue' in u: return rt.fulfill(json=J)
        if 'tender_id=like.done' in u: return rt.fulfill(json=[])
        if 'tender_id=eq.' in u: k=u.split('tender_id=eq.')[1].split('&')[0]; return rt.fulfill(json=[x for x in P if x['tender_id']==k])
        return rt.fulfill(json=P)
    if p=='v_cf': return rt.fulfill(json=T if 'offset=0' in u else [])
    if p=='v_premarket': return rt.fulfill(json=PM)
    if p=='desk_items' and r.method=='PATCH': patches.append(('desk',json.loads(r.post_data))); return rt.fulfill(json=[{}])
    if p=='desk_items': return rt.fulfill(json=DESK)
    if p=='award_history': return rt.fulfill(json=AH)
    if p=='tenders' and 'title' in u and 'build_core' in u: return rt.fulfill(json=[x|dict(build_core=json.dumps(V[x['id']])) for x in T if x['id'] in V])
    if p=='tenders' and 'build_core' in u: return rt.fulfill(json=[dict(id=k,build_core=json.dumps(v)) for k,v in V.items()])
    if p=='tenders' and 'parties' in u: return rt.fulfill(json=[dict(notice_id='n1',region='UKC',parties=[dict(roles=['buyer'],contactPoint=dict(name='Jo',telephone='000000000'))])])
    unk.add(p);return rt.fulfill(json=[])
ok=[]
def T_(n,c): ok.append(bool(c)); print('PASS' if c else 'FAIL',n)
def shot(pg,n,full=False): pg.screenshot(path=f'/tmp/br_{n}.png',full_page=full)
with sync_playwright() as pw:
    b=pw.chromium.launch(); c=b.new_context(viewport={'width':390,'height':1100},device_scale_factor=2); pg=c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    c.route('**/*.supabase.co/**',route); pg.goto('http://127.0.0.1:8769/bid.html'); pg.evaluate("localStorage.setItem('sb_lastvisit',String(Date.now()-3*86400000))"); pg.reload(); pg.fill('#liEmail','a'); pg.fill('#liPass','b'); pg.click('#liGo'); pg.wait_for_selector('#report',timeout=20000)
    txt=lambda:pg.inner_text('#list'); w=lambda:pg.evaluate('document.documentElement.scrollWidth')
    T_('Today first thing is Overdue',txt().strip().startswith('Overdue')); T_('five tabs + More',pg.locator('#tabs button:visible').all_inner_texts()==['Today','New work','Our bids','Call list','Search','More ▾']); print(pg.locator('#tabs button:visible').all_inner_texts())
    T_('auto review of the applied bid is overdue',"Farm decision tool" in txt().split('Due in the next')[0]); T_('no all-zero phone','000000000' not in txt()); T_('No early chat not on Today','uncrewed' not in pg.inner_html('#list').lower()); T_('question on Today','What does it sell?' in txt()); T_('list for Tammy, in the right name','A county register' in txt() and 'Not Insight' in txt()); T_('width today',w()==390); shot(pg,'today')
    pg.locator('[data-dcdone]',has_text='look again').last.click(); pg.wait_for_timeout(600); T_('checked moves an automatic date on',patches[-1][1]['next_date']==day(14)); pg.click('#undoBtn'); pg.wait_for_timeout(600)
    pg.click('[data-ook=yes]'); pg.wait_for_timeout(300); T_('Tammy approves her offer',patches[-1][1]['decision']=='yes' and 'Approved' in txt())
    pg.click('[data-ldone]'); pg.wait_for_timeout(300); T_('done takes it off',patches[-1][1]['decision']=='done' and 'A county register' not in txt())
    cnt=pg.evaluate("newWork(PMROWS,Object.values(BIDS)).open.length")
    pg.click('#tabs [data-m=shortlist]'); t0=time.time(); pg.wait_for_selector('[data-sec=fresh]'); print('open ms',int(1000*(time.time()-t0)))
    T_('count shared',f'{cnt} tenders to look at' in txt()); T_('20 rows then more',pg.locator('[data-sec=fresh] .slst').count()==20); pg.click('[data-secmore=fresh]'); T_('more rows',pg.locator('[data-sec=fresh] .slst').count()==25)
    T_('others folded',pg.locator('details.sec[open]').count()==1); shot(pg,'new')
    for k in ['older','over','no','earlyno','early']: pg.click(f'[data-sec={k}] summary >> nth=0'); pg.wait_for_timeout(60)
    h=pg.inner_text('#list'); T_('no tags',not any(x in h for x in ['<parameter','<item','</why'])); T_('two points as bullets',pg.locator('[data-sec=older] li',has_text='Two point.').count()==1); T_('twin merged',pg.evaluate("ALLROWS.filter(t=>/Social Care Case/.test(t.title)).length")==1); T_('whole pounds','83,333.33' not in h and '£83,333' in h)
    T_('no in No','waste analysis' in pg.inner_text('[data-sec=no]')); T_('cap','Data migration' in pg.inner_text('[data-sec=over]')); T_('early no',"uncrewed" in pg.inner_text('[data-sec=earlyno]').lower()); T_('width new',w()==390)
    pg.locator('[data-sec=over] [data-askfor]').first.click(); T_('ask opens once',pg.locator('[data-sec=over] .askform').count()==1)
    s=pg.locator('[data-sec=older] .slst').first; s.select_option('no-bid'); pg.wait_for_selector('#sheet'); pg.click('#shGo'); T_('needs reason','Tap a reason' in pg.inner_text('#shMsg')); pg.click('[data-tap="Too far away"]'); pg.click('#shGo'); pg.wait_for_timeout(1200)
    T_('not for us saved',patches[-1][1]['stage']=='no-bid' and patches[-1][1]['checklist']['outcome']['why']==['Too far away'] and patches[-1][1]['feedback']=='Not bidding: Too far away')
    pg.click('#tabs [data-m=bids]'); pg.wait_for_selector('.pstage'); T_('Mark as Lost offered on the farm bid only',pg.locator('[data-lost]').count()==1)
    T_('every live bid has a date',pg.locator('tr:has([data-drop]) td:nth-child(3)').all_inner_texts() and all('20' in x for x in pg.locator('tr:has([data-drop]) td:nth-child(3)').all_inner_texts())); T_('status names',pg.locator('.pstage').first.locator('option').all_inner_texts()==['Deciding','Working on it','Applied','On the list','Won','Lost','Not bidding'])
    T_('width bids',w()==390); shot(pg,'bids'); pg.click('[data-lost]'); pg.click('[data-tap="Price too high"]'); pg.fill('#shWho','Rival Ltd'); pg.fill('#shWin','70000'); shot(pg,'lost'); pg.click('#shGo'); pg.wait_for_timeout(800)
    x=patches[-1][1]; T_('lost saved',x['stage']=='lost' and x['checklist']['outcome']['winner']=='Rival Ltd' and x['next_action']=='Ask for feedback' and x['feedback']=='Lost: Price too high. Won by Rival Ltd at £70,000')
    pg.click('#undoBtn'); pg.wait_for_timeout(600); T_('undo',[p for p in P if p['id']=='b1'][0]['stage']=='submitted'); pg.click('[data-lost]'); pg.click('[data-tap="Price too high"]'); pg.click('#shGo'); pg.wait_for_timeout(600)
    pg.locator('[data-date]').first.click(); pg.click('[data-tap="1"]'); pg.click('[data-tap="14"]'); pg.click('#shGo'); pg.wait_for_timeout(600); T_('no closing date kept',patches[-1][1]['checklist'].get('no_close') is True and patches[-1][1]['next_date']==day(14))
    pg.click('[data-bv=archive]'); pg.wait_for_selector('[data-rk]'); T_('win line','won 0 of 2 decided' in txt()); print(pg.locator('[data-rk]').all_inner_texts()); T_('three need a reason','3 have no reason' in txt()); shot(pg,'res')
    pg.click('[data-rk=lost]'); pg.wait_for_timeout(500); T_('filter lost',pg.locator('.pstage').count()==2); pg.click('[data-rw="Price too high"]'); pg.wait_for_timeout(500); T_('filter reason',pg.locator('.pstage').count()==1)
    pg.click('[data-rk="not-pursuing"]'); pg.wait_for_timeout(500); pg.click('[data-say]'); T_('kind prefilled',pg.get_attribute('[data-tap="not-pursuing"]','aria-pressed')=='true'); pg.keyboard.press('Escape'); T_('escape closes',pg.locator('#sheet').count()==0)
    pg.click('[data-bv=skills]'); pg.wait_for_selector('[data-skill]'); T_('most common gap first with its count and value','Building architect' in pg.locator('[data-skill]').first.inner_text() and '2 tenders, £290,000' in pg.locator('[data-skill]').first.inner_text()); T_('width skills',w()==390)
    pg.locator('[data-skill] [data-tap="partner"]').first.click(); pg.wait_for_timeout(500); T_('plan saved',patches[-1][1]['checklist']['skills']['Building architect']['plan']=='partner'); shot(pg,'skills'); pg.click('[data-bv=skills]'); pg.wait_for_timeout(500); T_('plan kept',pg.locator('[data-skill] [data-tap="partner"]').first.get_attribute('aria-pressed')=='true')
    pg.click('#tabs [data-m=shortlist]'); pg.wait_for_selector('[data-sec=over]'); pg.click('[data-sec=over] summary >> nth=0'); pg.locator('[data-sec=over] .slst').first.select_option('no-bid'); pg.wait_for_selector('#sheet'); T_("agents' reading is ticked for her",pg.get_attribute('[data-tap="Systems architecture"]','aria-pressed')=='true' and pg.locator('#shGap').is_visible()); pg.click('[data-g=add][data-tap=learn]'); shot(pg,'gap'); pg.click('#shGo'); pg.wait_for_timeout(1200)
    o=patches[-1][1]; T_('skills and answer saved',o['checklist']['outcome']['skills']==['Building architect','Systems architecture'] and o['checklist']['outcome']['add']=='learn' and 'we lacked: building architect' in o['feedback'])
    pg.click('#tabs [data-m=today]'); pg.wait_for_selector('#report'); 
    for m in ['small','search']: pg.click(f'#tabs [data-m={m}]'); pg.wait_for_timeout(700); T_('width '+m,w()==390)
    pg.click('#moreBtn'); pg.click('#tabs [data-m=primes]'); pg.wait_for_timeout(600); T_('width primes',w()==390)
    small=pg.evaluate("[...document.querySelectorAll('.tag,.hint')].filter(e=>e.offsetParent&&parseFloat(getComputedStyle(e).fontSize)<13).length"); T_('13px',small==0); T_('no script errors',not errs); print(errs[:3],unk); b.close()
print(sum(ok),'of',len(ok))
