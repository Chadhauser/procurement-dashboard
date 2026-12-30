# The sales desk page on a phone. On 28 Dec 2026 one stray apostrophe left it blank for Peter; this opens it each way he can arrive.
import threading, functools, http.server, os, sys
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(*a): pass
s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=ROOT)); threading.Thread(target=s.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{s.server_port}/desk.html'
ROWS = [dict(id='email-glebe-1', kind='email', business='glebe', decision=None, decided_at=None, body=dict(buyer='Invented Town Council', why='An invented fact.', sample=True, to='clerk@example.org', subject='A question', text='Hello')),
        dict(id='counts-all', kind='counts', business='all', decision=None, decided_at=None, body=dict(week={}, month={})),
        dict(id='batch-1', kind='batch', business='all', decision=None, decided_at=None, body=dict(date='2027-01-05', practice=True, held=[dict(business='glebe', buyer='Held Parish Council', to='info@held.example')], waiting=['Glebe Assurance'])),
        dict(id='offer-glebe-1', kind='reply', business='glebe', decision=None, decided_at=None, body=dict(offer=True, buyer='Glebe Assurance', result='An invented result.', speed='By the day we agree.', included=['One thing', 'Two things', 'Three things'], you_do='Send the records once.', guarantee='Our own invented promise.', line="Reply yes and I'll send the plan.", price='', held=None)),
        dict(id='offer-contracts-1', kind='reply', business='contracts', decision=None, decided_at=None, body=dict(offer=True, buyer='Contracts', result='An invented result.', speed='By the day we agree.', included=['One thing', 'Two things', 'Three things'], you_do='Send the records once.', guarantee='Our own invented promise.', line="Reply yes and I'll send the plan.", price='', held=None)),
        dict(id='view-1', kind='reply', business='charity', decision=None, decided_at=None, body=dict(view=True, title='An invented view', text='One.\n\nTwo.', event='An event', date='2026-12-01', source='https://x.example', site='Insight', live=None)),
        dict(id='list-roles', kind='list', business='all', decision=None, decided_at=None, body=dict(rows=[dict(kind='clerk', buyer='Mudford Parish Council', role='clerk', happened='advert', date='2027-01-15', source='https://x.example')])),
        dict(id='list-words', kind='list', business='all', decision=None, decided_at=None, body=dict(rows=[dict(business='glebe', phrase='nobody had looked at the risk register', who='Mudford', kind='minutes', url='https://x.example')])),
        dict(id='one-shapes', kind='list', business='all', decision=None, decided_at=None, body=dict(one='shapes', order=0, title='One-person businesses: the shapes', say='Plain view.', shapes=[
            dict(shape='Snail apps in a store', how='Sold in the store.', note='', count=3, sales=8.5, hard=[], names=['SnailSoft', 'ShellCo'], tests=[dict(t='Customers arrive without a struggle', r='pass', why='3 of the 3 with an answer had buyers already looking')]),
            dict(shape='Famous snail people', how='Fans buy.', note='', count=1, sales=2, hard=['x'], names=['StarCo'], tests=[dict(t='Hard fail: needs a following Peter does not have', r='FAIL', why='3 of 3 already had one')])])),
        dict(id='one-rows-0', kind='list', business='all', decision=None, decided_at=None, body=dict(one='rows', order=1, rows=[dict(name='SnailSoft', founder='Jo Bloggs', country='UK', basis="founder's word", note='', cells=[dict(k='Revenue', v='$60K a month (claimed)', u='https://x.example/a'), dict(k='From first seeing it to paying', v='not found')])])),
        dict(id='listing-1', kind='listing', business='insight', decision=None, decided_at=None, body=dict(name='An invented list', free=True, open=True, place=1))]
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
            return rt.fulfill(json='peter' if 'desk_role' in u else ROWS)
        c.route('**/*.supabase.co/**', r); g.goto(URL)
        if signed: g.evaluate("localStorage.setItem('sb_refresh','r')")
        g.goto(URL); g.wait_for_timeout(800); t = g.inner_text('body')
        if case == 'signed in':
            T('desk shows', 'Invented Town Council' in t and 'Listings' in t); T('offers, a piece, new posts and words', all(x in t for x in ('The offers', 'An invented view', 'New in post', 'Words buyers use', 'Tammy approves this one')))
            T('offer waits for his yes and only his own has the button', 'First approve' in t and g.locator('#offers [data-d=yes]').count() == 1); T('a piece is not in the replies', 'An invented view' not in g.inner_text('#charity')); T('shapes show with score, count and hard fail', 'Sales score 8.5 of 10' in t and 'from 3 businesses' in t and 'from 1 business' in t and t.count('Hard fail') >= 2 and t.index('Snail apps') < t.index('Famous snail')); [d.click() for d in g.locator('#ideas > details > summary').all()]; [d.click() for d in g.locator('#ideas details details > summary').all()]; x = g.inner_text('#ideas'); T('each business opens with claimed, not found and its source', '(claimed)' in x and 'not found' in x and g.locator('#ideas a[href="https://x.example/a"]').is_visible()); g.screenshot(path='/home/claude/work/one.png', full_page=True); g.click('#glebe details:has-text("Held: 1") summary'); T('a held buyer is shown with the address found', 'Held Parish Council' in g.inner_text('#glebe') and 'info@held.example' in g.inner_text('#glebe')); g.click('#roles summary'); T('source link on a new post', g.locator('#roles a[href="https://x.example"]').is_visible()); g.screenshot(path='/tmp/desk_full.png', full_page=True); g.screenshot(path='/tmp/desk_phone.png')
        elif case == 'no answer': T('says it is opening', 'Opening your desk' in t); g.wait_for_timeout(10000); T('then offers sign-in', g.is_visible('#go'))
        else:
            T(case + ': sign-in shows', g.is_visible('#go')); g.fill('#em', 'x@example.org'); g.fill('#pw', 'x'); g.click('#go'); g.wait_for_timeout(700); T(case + ': desk after sign-in', 'Invented Town Council' in g.inner_text('body'))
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
        if case != 'used link': T(case + ': desk shows', 'Invented Town Council' in g.inner_text('body')); T(case + ': stays signed in, link gone from the address', g.evaluate("localStorage.getItem('sb_refresh')") == 'r2' and 'token' not in g.url)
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
    g.click('#setpw'); g.fill('#np', 'short'); g.click('#savepw'); T('short password refused, nothing sent', not puts and '10 characters' in g.inner_text('#pm')); g.screenshot(path='/tmp/desk_pw.png')
    g.fill('#np', 'invented-pass-1'); g.click('#savepw'); g.wait_for_timeout(500)
    T('password saved, after renewing an old sign-in', len(puts) == 2 and puts[1] == ('PUT', '{"password":"invented-pass-1"}', 'Bearer t') and 'Saved' in g.inner_text('#pm')); T('password not left on the page or kept', g.input_value('#np') == '' and 'invented-pass' not in g.evaluate('JSON.stringify(localStorage)'))
    g.fill('#np', 'invented-pass-1'); g.click('#savepw'); g.wait_for_timeout(400); T('a refusal is shown', 'should be different' in g.inner_text('#pm')); T('set password: no script errors, fits the phone', not er and g.evaluate('document.documentElement.scrollWidth') == 390)
print(sum(ok), 'of', len(ok)); sys.exit(sum(ok) != len(ok))
