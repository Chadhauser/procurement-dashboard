# The sales desk page on a phone. On 28 Dec 2026 one stray apostrophe left it blank for Peter; this opens it each way he can arrive.
import threading, functools, http.server, os, sys
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(*a): pass
s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=ROOT)); threading.Thread(target=s.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{s.server_port}/desk.html'
ROWS = [dict(id='email-glebe-1', kind='email', business='glebe', decision=None, decided_at=None, body=dict(buyer='Invented Town Council', why='An invented fact.', sample=True, to='clerk@example.org', subject='A question', text='Hello')),
        dict(id='counts-all', kind='counts', business='all', decision=None, decided_at=None, body=dict(week={}, month={}, people=[dict(buyer='Invented Mill Limited', business='ai', stage='quoted £950', next='follow up if quiet', date='2099-01-11')])),
        dict(id='batch-1', kind='batch', business='all', decision=None, decided_at=None, body=dict(date='2027-01-05', practice=True, held=[dict(business='glebe', buyer='Held Parish Council', to='info@held.example')], waiting=['Glebe Assurance'])),
        dict(id='offer-glebe-1', kind='reply', business='glebe', decision=None, decided_at=None, body=dict(offer=True, buyer='Glebe Assurance', result='An invented result.', speed='By the day we agree.', included=['One thing', 'Two things', 'Three things'], you_do='Send the records once.', guarantee='Our own invented promise.', line="Reply yes and I'll send the plan.", price='', held=None)),
        dict(id='offer-contracts-1', kind='reply', business='contracts', decision=None, decided_at=None, body=dict(offer=True, buyer='Contracts', result='An invented result.', speed='By the day we agree.', included=['One thing', 'Two things', 'Three things'], you_do='Send the records once.', guarantee='Our own invented promise.', line="Reply yes and I'll send the plan.", price='', held=None)),
        dict(id='view-1', kind='reply', business='charity', decision=None, decided_at=None, body=dict(view=True, title='An invented view', text='One.\n\nTwo.', event='An event', date='2026-12-01', source='https://x.example', site='Insight', live=None)),
        dict(id='list-roles', kind='list', business='all', decision=None, decided_at=None, body=dict(rows=[dict(kind='clerk', buyer='Mudford Parish Council', role='clerk', happened='advert', date='2027-01-15', source='https://x.example')])),
        dict(id='list-words', kind='list', business='all', decision=None, decided_at=None, body=dict(rows=[dict(business='glebe', phrase='nobody had looked at the risk register', who='Mudford', kind='minutes', url='https://x.example')])),
        dict(id='research-gaps', kind='list', business='all', decision=None, decided_at=None, body=dict(gaps=[dict(title='SnailSync ' + str(i), where='Chrome Web Store', lines=['Chrome Web Store. 12,000 users, rated 3.1 out of 5, $4 a month.', 'Buyers say: "It stops syncing every Monday"', '15,625 buyers at £32.00 a year makes £500,000: about 131 products like this one.'], build='A sync that says when it stops.', sum='£500,000 / £32.00', open='All five tests proved.', note='', page='https://x.example/p', cells=[dict(k='Its price', v='$4 a month', q='$4 per month Upgrade', u='https://x.example/a'), dict(k='Who makes it', v='not found')]) for i in range(5)],
            asked='Where are buyers unhappy?', found='5 of 5 gaps.', needs='Pick one, or none.', own=['CalWeave: 40 installs.', 'Books: £1.'], read=['Chrome Web Store: allowed'], unread=['Etsy: its robots file bars the listing pages'])),
        dict(id='listing-1', kind='listing', business='insight', decision=None, decided_at=None, body=dict(name='An invented list', free=True, open=True, place=1))]
for b in ('ai', 'insight', 'charity'):
    ROWS.append(dict(id='offer-' + b + '-1', kind='reply', business=b, decision=None, decided_at=None, body=dict(ROWS[3]['body'], buyer={'ai': 'AI set-up', 'insight': 'Insight finance work', 'charity': 'Insight charity examinations'}[b])))
for b, n in (('glebe', 'Glebe Assurance'), ('ai', 'AI set-up'), ('insight', 'Insight finance work'), ('charity', 'Insight charity examinations')):
    ROWS.append(dict(id='give-' + b + '-1', kind='reply', business=b, decision=None, decided_at=None, body=dict(give=True, buyer=n, name='An invented page', text='ONE PAGE ON ' + b, needs='your fee' if b == 'charity' else None)))
ROWS.append(dict(id='email-insight-1', kind='email', business='insight', decision=None, decided_at=None, body=dict(buyer='Invented Joinery Limited', why='An invented fact.', sample=True, to='jo@example.org', subject='Money owed', text='Hello Jo')))
for i, b, paid in (('glebe-1', 'glebe', 412.5), ('charity-9', 'charity', None)):
    ROWS.append(dict(id='fee-' + i, kind='reply', business=b, decision=None, decided_at=None, body=dict(fee=True, buyer='Invented ' + ('Town Council' if paid else 'Trust'), what='internal auditor' if paid else 'examiner', paid=paid, words='Snail Audits internal audit £412.50' if paid else None, when='May 2026', url='https://x.example/may', why='its accounts do not give the fee', suggest=595, reason='Your market guide.', ours='two checks a year')))
ROWS.append(dict(id='email-insight-2', kind='email', business='insight', decision=None, decided_at=None, body=dict(buyer='Invented Barns Limited', why='x', sample=True, wait='the new office address', to='al@example.org', subject='Money owed', text='Hello Al')))
import datetime as dt
D = lambda n: str(dt.date.today() + dt.timedelta(days=n))
for i, n, o in (('accounts', 12, {}), ('vat', 38, {}), ('ct', 34, {}), ('cima', 0, dict(unsure='the day could not be found')), ('late', -5, dict(overdue=True)), ('far', 200, {}), ('filed', -2, dict(ch=True)), ('own-x', 20, dict(who='Peter', company=''))):
    ROWS.append(dict(id='todo-' + i, kind='todo', business='all', decision=None, decided_at=None, body={**dict(what='Do the invented ' + i, company='Edwards Bros', due=D(n), who='accountant', source='https://x.example/' + i, note='A note.', checked='Companies House, read this morning', unsure='', overdue=False), **o}))
ROWS.append(dict(id='todo-old', kind='todo', business='all', decision='done', decided_at='2026-12-01T10:00:00Z', body=dict(what='An old thing', company='Insight', due='2026-12-02', who='Peter')))
ROWS.append(dict(id='list-jobs', kind='list', business='all', decision=None, decided_at=None, body=dict(rows=[dict(what='First job', done=True, words='done 11:20'), dict(what='Second job', done=False, words='next')])))
ROWS.append(dict(id='samples-ai-1', kind='reply', business='ai', decision=None, decided_at=None, body=dict(samples=True, buyer='AI set-up: two samples', emails=[dict(buyer='Newt & Toad LLP', to='jo@newt.example', person='Jo Newt', people=9, subject='AI', text='Hi Jo', found_at='https://newt.example/team'), dict(buyer='Snail Law Limited', to='al@snail.example', person='Al Snail', people=4, subject='AI', text='Hi Al', found_at='https://snail.example')], outline='THE AI REVIEW page', terms='Not the register.', ready=31)))
ROWS.append(dict(id='counts-ai', kind='counts', business='ai', decision=None, decided_at=None, body=dict(week=dict(sent=12, replies=2, setups=1))))
ROWS.append(dict(id='said-abc', kind='reply', business='ai', decision='yes', decided_at='2027-01-06T10:00:00Z', body=dict(buyer='Invented Mill Limited', said='yes', draft='here', kind='yes', date='2027-01-06')))
ROWS[1]['body']['people'][0]['id'] = 'said-abc'
ROWS.append(dict(id='list-sender', kind='list', business='all', decision=None, decided_at=None, body=dict(check='edwardsbros.co.uk: SPF pass, DKIM FAIL (no key published), DMARC pass. Checked 1 January.', ok=False, stopped='Sending stopped on 12 January: returned email, Invented Parish Council. 550 5.1.1. Nothing else from this batch will go.', lines=[dict(ok=True, words='hello@ forwards to your inbox: PASS.')])))
ROWS.append(dict(id='list-fc', kind='list', business='all', decision=None, decided_at=None, body=dict(week=dict(sent=40, replies=3, won=1), ever=dict(sent=40, replies=3, won=1), a_day=10, began='2027-01-05', stopped=None, listings=[dict(name='Snail List', status='submitted')])))
def _mail(i, **k): return dict(id=i, kind='reply', business='all', decision=None, decided_at=None, body={**dict(inbox=True, pile='needs', buyer='Jo Newt', to='jo@newt.example', subject='Help', wants='wants a price for Cyber Essentials', deadline=None, said='Can you help?', draft='Hi Jo\n\nIt is £450.\n\nPeter', red=[dict(words='£450', what='a price')], careful='', files=[], at='2027-01-09T10:00', yes=True, status='', edited=''), **k})
ROWS += [_mail('inbox-a'), _mail('inbox-b', buyer='Al Toad', deadline='2027-01-12', wants='form due', draft='', red=[]), _mail('inbox-t', buyer='Tammy', pile='tammy', wants='smaller pdf'), _mail('inbox-s', buyer='Old Newt', status='sent'), dict(id='inbox-days', kind='list', business='all', decision=None, decided_at=None, body=dict(yes=True, began='2027-01-01', read_at='2027-01-09T10:15+00:00', days=[dict(date='2027-01-09', needs=2, tammy=1, noise=[['Snail News', 'Ten snails', 'newsletter']])]))]
ROWS.append(dict(id='list-mail-lead-triggers', kind='list', business='all', decision=None, decided_at=None, body=dict(title='PassCyber leads', subject='2 to ring', text='1. Snail Ltd <b>x</b>\nhttps://x.example/a', date='2027-01-07')))
ROWS.append(dict(id='research-skills', kind='list', business='all', decision=None, decided_at=None, body=dict(asked='What do they do?', found='Nine lines.', needs='The numbers you want.', lines=['Links: snail line %d.' % i for i in range(9)], note='Licences checked.')))
ROWS.append(dict(id='research-koerner', kind='list', business='all', decision=None, decided_at=None, body=dict(koerner=True, done=False, asked='What do they share?', found='40 of 448 episodes read, 30 businesses.', needs='Nothing yet: still reading.', lines=['First customers: phone calls 12 of 28.'] + ['Line %d: snail %d of 9.' % (i, i) for i in range(9)], full=[dict(k='Who buys', v=['local trades: 9 of 30'])],
    top=[dict(title='Snail polish', ep='Ep. #1', score=6, line='$9,000 a month', tests=['desk only: yes'], facts=['The price: $90'], why='w')], shared=['charge monthly: 6 of 10'], uk=[dict(id='r', what='reviews', firms=[dict(name='Newt Reviews', cells=dict(who=dict(v='reviews', q='we get reviews', u='https://x.example/n'), charges=dict(v='not found'), clients=dict(v='not found')))])], notes=['Claimed, not checked.'])))
ROWS.append(dict(id='fc-1', kind='reply', business='all', decision='yes', decided_at='2027-01-06T10:00:00Z', body=dict(fc=True, buyer='Finance Clearly: jo@newt.example', gist='asks for a fee', said='Our fee is', draft='Hi Jo')))
ok = []
def T(n, c): ok.append(bool(c)); print('PASS' if c else 'FAIL', n)
with sync_playwright() as p:
    b = p.chromium.launch()
    for case, signed in (('signed in', 1), ('sign-in expired', 1), ('no answer', 1), ('new phone', 0)):
        c = b.new_context(viewport={'width': 390, 'height': 844}); g = c.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)))
        def r(rt):
            u = rt.request.url
            if '/auth/' in u:
                if case == 'no answer': return
                if case == 'sign-in expired' and 'refresh' in u: return rt.fulfill(status=400, json={'msg': 'Invalid Refresh Token'})
                return rt.fulfill(json={'access_token': 't', 'refresh_token': 'r', 'user': {'email': 'x@example.org'}})
            if rt.request.method == 'POST' and 'desk_items' in u: return rt.fulfill(status=201, body='')
            return rt.fulfill(json='peter' if 'desk_role' in u else ROWS)
        c.route('**/*.supabase.co/**', r); g.goto(URL)
        if signed: g.evaluate("localStorage.setItem('sb_refresh','r')")
        g.goto(URL); g.wait_for_timeout(800); t = g.inner_text('body')
        if case == 'signed in':
            g.screenshot(path='/tmp/desk_phone.png'); inside = lambda q: (lambda r: r['y'] >= 0 and r['y'] + r['height'] <= 844)(g.locator(q).first.bounding_box())
            T('first screen, no scrolling: the four numbers and all of Needs you', inside('.nums') and inside('#needs') and 'Needs you: 12' in t)
            T('order: numbers, needs you, his inbox, buyers talking to us, businesses, Tuesday, the rest', g.evaluate("[...document.querySelectorAll('#page>*')].map(e=>e.id||e.className).join()") == 'nums,needs,inbox,crm,biz,batch,more')
            T('each line in Needs you can be read in full', g.evaluate("[...document.querySelectorAll('#needs>.list>.one .cut')].filter(e=>e.offsetWidth).every(e=>e.scrollWidth<=e.clientWidth)"))
            T('nothing is open', g.locator('#page details[open]').count() == 0); T('no section is longer than a phone screen', all(h <= 844 for h in g.evaluate("[...document.querySelectorAll('#page>*')].map(e=>e.getBoundingClientRect().height)")))
            T('no line is taller than two lines of text', all(h <= 70 for h in g.evaluate("[...document.querySelectorAll('#page .one')].filter(e=>e.offsetHeight).map(e=>e.offsetHeight)")))
            T('needs you only: no research on it', 'snail' not in t.lower() and g.locator('#ideas').count() == 0); T('an approve button beside each, and never for hers', g.locator('#needs .list>.one>button').count() == 4 and g.locator('[data-id=offer-contracts-1][data-d=yes]').count() == 0)
            g.click('#needs summary:has-text("Show the other 7")'); T('the rest of what needs him opens', g.locator('#needs .one').count() == 12 and 'An invented view' in g.inner_text('#needs'))
            g.click('#needs .one:has-text("Charities") >> nth=0 >> summary'); T('a line opens to the full text and says what it needs', 'ONE PAGE ON charity' in g.inner_text('#needs') and 'your fee' in g.inner_text('#needs')); g.click('#needs .one:has-text("Charities") >> nth=0 >> summary'); T('and closes again', 'ONE PAGE ON charity' not in g.inner_text('#needs'))
            x = g.inner_text('#inbox'); T('his inbox: dated first, one line each, noise counted, no email text', x.index('Al Toad') < x.index('Jo Newt') and 'Your inbox: 2' in x and 'Last read 9 Jan, 10:15' in x and 'Noise' in x and 'Snail News' not in x and 'Can you help' not in x and 'Old Newt' not in x)
            g.click('#inbox summary:has-text("Jo Newt")'); z = g.locator('#inbox [data-k=inbox-a]'); T('the price in our reply is red', z.locator('pre b.bad').inner_text() == '£450'); T('yes, no and change', z.locator('[data-d=yes]').count() == 1 and z.locator('[data-d=no]').count() == 1 and z.locator('summary:has-text("Change")').count() == 1); g.screenshot(path='/tmp/desk_inbox.png', full_page=True)
            g.click('#inbox summary:has-text("From Tammy")'); g.click('#inbox [data-k=inbox-t] > summary'); T('Tammy is shown and cannot be answered', g.locator('#inbox [data-k=inbox-t] [data-d=yes]').count() == 0 and g.locator('#inbox [data-k=inbox-t] textarea').count() == 0)
            g.click('#batch summary >> nth=0'); T('Tuesday opens to one line an email', '2 emails' in g.inner_text('#batch') and 'Invented Town Council' in g.inner_text('#batch') and 'Hello' not in g.inner_text('#batch') and g.locator('#batch [data-d=release]').count() == 1); g.click('#batch .one .one summary >> nth=0'); T('an email on hold is not counted, and says so', '1 on hold' in g.inner_text('#batch')); T('and the email on a tap', 'Hello' in g.inner_text('#batch'))
            g.click('#glebe summary >> nth=0'); T('an empty part says so in one line', 'Nothing this week' in g.inner_text('#glebe')); g.click('#glebe details:has-text("Held: 1") >> nth=-1 >> summary'); T('a held buyer is shown with the address found', 'Held Parish Council' in g.inner_text('#glebe') and 'info@held.example' in g.inner_text('#glebe'))
            g.click('#more summary:has-text("Jobs you gave us")'); T('his jobs: how many are done, one line each', '1 of 2 done' in g.inner_text('#more') and 'done 11:20' in g.inner_text('#more'))
            g.click('#more summary:has-text("PassCyber leads")'); T('a report opens on a tap, its links work, its text is never markup', g.locator('#more a[href="https://x.example/a"]').is_visible() and '<b>x</b>' in g.inner_text('#more')); g.click('#more summary:has-text("PassCyber leads")')
            g.click('#more summary:has-text("New in post")'); g.click('#more summary:has-text("Council clerks")'); T('source link on a new post', g.locator('#more details[data-k=roles] a[href="https://x.example"]').first.is_visible()); g.screenshot(path='/tmp/desk_full.png', full_page=True)
            sent = []; g.on('request', lambda q: q.method == 'PATCH' and sent.append(q.post_data))
            z = g.locator('#needs .one:has-text("Invented Town Council")').first; T('a yes to the suggested price sits beside the row', z.locator('> button').inner_text() == 'Yes £595'); z.locator('summary').first.click(); x = z.inner_text(); T('what they paid, their words, the source, our suggestion', '£412.50' in x and 'Snail Audits' in x and z.locator('a[href="https://x.example/may"]').count() == 1 and 'Suggested quote: £595' in x); g.screenshot(path='/tmp/desk_fee.png')
            z.locator('input').fill('about 6'); z.locator('[data-own]').click(); T('a price that is not a number is refused', not sent and 'whole pounds' in g.inner_text('#msg')); z.locator('input').fill('£650'); z.locator('[data-own]').click(); g.wait_for_timeout(300); T('his own price is saved as typed', len(sent) == 1 and '"decision":"fee:650"' in sent[0])
            T('and shows as his', 'your price £650' in g.inner_text('#more') or g.locator('#more [data-k="fee-glebe-1"]').count() == 1 and 'your price £650' in g.locator('#more [data-k="fee-glebe-1"]').first.text_content()); T('nothing found says so', 'last fee not found' in g.locator('#needs').text_content())
            T('the domain check and a stopped batch are on the page', all(w in g.inner_text('#sender') for w in ('DKIM FAIL', 'Sending stopped on 12 January', 'Nothing can be sent', 'hello@ forwards to your inbox: PASS')))
            T('AI set-up is one line: sent, replies, reviews and set-ups bought', '12 sent, 2 replies, 0 reviews bought, 1 set-ups bought' in g.inner_text('#ai-week'))
            g.click('#needs summary:has-text("AI set-up: two samples")'); x = g.inner_text('#needs'); T('two samples, the page they get, one Yes', all(w in x for w in ('Hi Jo', 'Hi Al', 'THE AI REVIEW page', 'Yes, use these'))); g.screenshot(path='/tmp/desk_samples.png'); g.click('#needs summary:has-text("AI set-up: two samples")')
            g.click('#crm summary'); sent.clear(); g.click('#crm button:has-text("Bought the review")'); g.wait_for_timeout(300); T('a sale is one press on the buyer', 'said-abc' in ''.join(sent) + g.inner_html('#crm') and '"decision":"bought-review"' in ''.join(sent)); g.click('#crm summary')
            T('buyers talking to us: one line, next step and date', all(w in g.inner_text('#crm') for w in ('Invented Mill', 'quoted £950', 'next: follow up', '11 Jan')))
            g.click('#tab-todo'); x = g.inner_text('#page'); g.screenshot(path='/tmp/desk_todo.png'); T('to do: overdue first and in red, then nearest first', [e.split()[-1] for e in g.locator('.due .cut b').all_text_contents()[:6]] == ['late', 'filed', 'cima', 'accounts', 'own-x', 'ct'] and g.evaluate("getComputedStyle(document.querySelector('.late .d b')).color") == 'rgb(178, 50, 37)')
            T('days left, date, who, company on the line', all(w in x for w in ('5d late', 'today', '12d', 'Edwards Bros, accountant', 'Edwards Bros, accountant, date not proved'))); T('past 60 days and what is done stay folded', 'invented far' not in x and 'An old thing' not in x and 'Later: 1' in x and 'Done: 1' in x); T('to do fits one phone screen', g.evaluate("document.querySelector('#page').getBoundingClientRect().bottom") <= 844)
            T('a filing is not overdue unless Companies House says so', 'Overdue: 1' in x and 'passed' in x)
            g.click('.due:has-text("accounts") summary'); T('the source opens on a tap', g.locator('.due a[href="https://x.example/accounts"]').is_visible() and 'Checked: Companies House' in g.inner_text('#page')); g.click('.due:has-text("accounts") summary'); sent.clear()
            g.locator('.due:has-text("accounts") > button').click(); g.wait_for_timeout(300); T('a tick marks it done, with the date', '"decision":"done"' in sent[0] and 'Done: 2' in g.inner_text('#page') and 'Done ' in g.locator('[data-k="todo-accounts"]').text_content())
            made = []; g.on('request', lambda q: q.method == 'POST' and 'desk_items' in q.url and made.append(q.post_data)); g.fill('#own', 'ring the vet'); g.click('#add button'); T('no date, nothing saved', not made and 'MOT 14 March' in g.inner_text('#msg'))
            g.fill('#own', 'MOT on 14 March 2099'); g.click('#add button'); g.wait_for_timeout(300); T('one box adds a line', len(made) == 1 and '"what":"MOT","company":"","due":"2099-03-14"' in made[0] and '"id":"todo-own-' in made[0] and 'Later: 2' in g.inner_text('#page'))
            P = lambda t: g.evaluate('t => { var x = parse(t); return x && [x.what, x.due]; }', t); T('dates read as he would type them', P('Tyres 3/4/2099') == ['Tyres', '2099-04-03'] and P('by 1st of Feb 2099 pay the vet') == ['pay the vet', '2099-02-01'] and P('Fence tomorrow') == ['Fence', D(1)] and P('X 31 February 2099') is None and P('Levels 1 Jan')[1] >= D(0) and P('29/2/99 thing') is None)
            g.click('#tab-research'); x = g.inner_text('#skills'); T('public skills: nine numbered lines and what he has to answer', g.locator('#skills .ten li').count() == 9 and 'The numbers you want' in x); x = g.inner_text('#koerner'); T('the podcast: ten lines with counts, the rest on a tap', g.locator('#koerner .ten li').count() == 10 and 'phone calls 12 of 28' in x and 'local trades' not in x and 'Newt Reviews' not in x); g.screenshot(path='/tmp/desk_koerner.png', full_page=True)
            g.click('#koerner summary:has-text("In the UK")'); T('a UK firm with its source', g.locator('#koerner a[href="https://x.example/n"]').is_visible() and 'not found' in g.inner_text('#koerner')); g.click('#koerner summary:has-text("In the UK")')
            x = g.inner_text('#ideas'); T('research: asked, found, needs, then three lines a gap and no detail', all(w in x for w in ('Asked', 'Found', 'Needs from you', 'SnailSync 4')) and g.locator('.gap').count() == 5 and g.locator('.gap').first.locator('.cut3').count() == 3 and 'We would build' not in x and 'robots file' not in x and g.locator('#needs').count() == 0); g.screenshot(path='/tmp/desk_research.png')
            g.click('.gap summary >> nth=0'); x = g.inner_text('#ideas'); T('the detail opens on a tap, with its sources', 'We would build' in x and 'not found' in x and g.locator('#ideas a[href="https://x.example/a"]').first.is_visible()); g.click('#ideas summary:has-text("Which marketplaces")'); T('what was not read says why', 'robots file bars' in g.inner_text('#ideas')); g.click('#tab-needs'); T('and back to what needs him', g.locator('#needs').count() == 1)
        elif case == 'no answer': T('says it is opening', 'Opening your desk' in t); g.wait_for_timeout(10000); T('then offers sign-in', g.is_visible('#go'))
        else:
            T(case + ': sign-in shows', g.is_visible('#go')); g.fill('#em', 'x@example.org'); g.fill('#pw', 'x'); g.click('#go'); g.wait_for_timeout(700); T(case + ': desk after sign-in', 'Needs you' in g.inner_text('body'))
        T(case + ': no script errors, fits the phone', not er and g.evaluate('document.documentElement.scrollWidth') == 390); c.close()
with sync_playwright() as p:
    b = p.chromium.launch(); SBU = 'https://xeadalusejspxhqesisv.supabase.co'; IDX = URL.replace('desk.html', 'index.html')
    for case in ('paste', 'paste the page that would not open', 'tap', 'tap via front page', 'used link'):
        c = b.new_context(viewport={'width': 390, 'height': 844}); g = c.new_page(); er = []; asked = []; g.on('pageerror', lambda e: er.append(str(e)))
        def r2(rt):
            u = rt.request.url
            if '/auth/' in u: asked.append((u, rt.request.post_data)); return rt.fulfill(json={} if '/otp' in u else {'access_token': 't', 'refresh_token': 'r2', 'user': {'email': 'x@example.org'}})
            return rt.fulfill(json='peter' if 'desk_role' in u else ROWS)
        c.route('**/*.supabase.co/**', r2)
        if case == 'paste':
            g.goto(URL); g.wait_for_timeout(400); g.screenshot(path='/tmp/desk_login.png'); g.click('#mailme'); g.wait_for_timeout(400); T('asks for a link, never makes a new user', '"create_user":false' in asked[0][1])
            g.fill('#ln', 'https://evil.example/verify?token=abc'); g.click('#uselink'); T('another site refused', 'not the sign-in link' in g.inner_text('#lk') and len(asked) == 1)
            g.fill('#ln', SBU + '/auth/v1/verify?token=abc123&type=magiclink&redirect_to=x'); g.click('#uselink')
        elif case.startswith('paste the'):
            g.goto(URL); g.fill('#ln', 'http://localhost:3000/#error=access_denied&error_description=expired'); g.click('#uselink'); T('used address says so', 'already used' in g.inner_text('#lk'))
            g.fill('#ln', 'http://localhost:3000/#access_token=a&expires_in=3600&refresh_token=zz&token_type=bearer&type=magiclink'); g.click('#uselink')
        elif case == 'used link': g.goto(URL + '#error=access_denied&error_description=expired'); g.wait_for_timeout(400); T('used link says so', 'Ask for a new one' in g.inner_text('#lk'))
        else: g.goto((IDX if 'front' in case else URL) + '#access_token=a&refresh_token=zz&type=magiclink')
        g.wait_for_timeout(900)
        if case != 'used link': T(case + ': desk shows', 'Needs you' in g.inner_text('body')); T(case + ': stays signed in, link gone from the address', g.evaluate("localStorage.getItem('sb_refresh')") == 'r2' and 'token' not in g.url)
        T(case + ': no script errors', not er); c.close()
with sync_playwright() as p:
    c = p.chromium.launch().new_context(viewport={'width': 390, 'height': 844}); g = c.new_page(); er = []; puts = []; g.on('pageerror', lambda e: er.append(str(e)))
    def r3(rt):
        u = rt.request.url
        if u.endswith('/auth/v1/user'):
            puts.append((rt.request.method, rt.request.post_data, rt.request.headers.get('authorization')))
            return rt.fulfill(status=401, json={}) if len(puts) == 1 else rt.fulfill(status=422, json={'msg': 'New password should be different'}) if len(puts) == 3 else rt.fulfill(json={'id': 'x'})
        if '/auth/' in u: return rt.fulfill(json={'access_token': 't', 'refresh_token': 'r', 'user': {'email': 'x@example.org'}})
        return rt.fulfill(json='peter' if 'desk_role' in u else ROWS)
    c.route('**/*.supabase.co/**', r3); g.goto(URL); g.evaluate("localStorage.setItem('sb_refresh','r')"); g.reload(); g.wait_for_timeout(600)
    g.click('#settings > summary'); g.click('#setpw'); g.fill('#np', 'short'); g.click('#savepw'); T('short password refused, nothing sent', not puts and '10 characters' in g.inner_text('#pm')); g.screenshot(path='/tmp/desk_pw.png')
    g.fill('#np', 'invented-pass-1'); g.click('#savepw'); g.wait_for_timeout(500)
    T('password saved, after renewing an old sign-in', len(puts) == 2 and puts[1] == ('PUT', '{"password":"invented-pass-1"}', 'Bearer t') and 'Saved' in g.inner_text('#pm')); T('password not left on the page or kept', g.input_value('#np') == '' and 'invented-pass' not in g.evaluate('JSON.stringify(localStorage)'))
    g.fill('#np', 'invented-pass-1'); g.click('#savepw'); g.wait_for_timeout(400); T('a refusal is shown', 'should be different' in g.inner_text('#pm')); T('set password: no script errors, fits the phone', not er and g.evaluate('document.documentElement.scrollWidth') == 390)
print(sum(ok), 'of', len(ok)); sys.exit(sum(ok) != len(ok))
