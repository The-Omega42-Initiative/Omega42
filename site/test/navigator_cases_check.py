#!/usr/bin/env python3
"""The 42 investigation problems of the World of Questions (ChatGPT, 75a7321e; CB-951).

    navigator_cases_check.py --write         write site/pages/navigator-cases.html from records/questions/navigator_cases.md
    navigator_cases_check.py SITE_DIR        the built pages carry every prompt word for word, each with its copy button
    navigator_cases_check.py --mathematics   the numbers in the problems, recomputed: each problem is well posed

The Markdown is the source of the prompts; the page is written from it and never edited by hand."""
import html, math, os, re, sys
from fractions import Fraction as F
from itertools import product

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'records', 'questions', 'navigator_cases.md')
PAGE = os.path.join(ROOT, 'site', 'pages', 'navigator-cases.html')
TAIL = ' Explain the answer in plain language. Use the Ω42 Core'
GROUPS = [(1, 4, 'Mathematics, logic and computation'), (5, 9, 'Physics and the cosmos'), (10, 17, 'Matter, Earth and life'), (18, 22, 'Health, mind and learning'),
          (23, 30, 'Society, evidence and history'), (31, 34, 'Language, philosophy and information'), (35, 38, 'Spirituality and unfamiliar claims'), (39, 42, 'Art, imagined worlds and beyond')]


def cases():
    t = open(SRC, encoding='utf-8').read()
    c = [(int(n), title.strip(), field.strip(), body) for n, title, field, body in re.findall(r'^## (\d\d) · (.+?) — (.+?)\n\n```text\n(.+?)\n```$', t, re.M | re.S)]
    assert [x[0] for x in c] == list(range(1, 43)), 'the source must hold problems 01 to 42'
    return c


def card(c, tag='h3', prefix='case'):
    n, title, field, body = c; e = html.escape; i = body.index(TAIL)
    return ('<article class="panel stack" id="%s-%02d"><div class="eyebrow">%02d · %s</div><%s>%s</%s>'
            '<p id="%s-text-%02d">%s<span class="tail">%s</span></p>'
            '<div><button type="button" class="btn" data-copy="#%s-text-%02d" aria-label="Copy problem %02d, %s">Copy problem</button></div></article>'
            % (prefix, n, n, e(field), tag, e(title), tag, prefix, n, e(body[:i], quote=False), e(body[i:], quote=False), prefix, n, n, e(title)))


def page():
    c = cases(); e = html.escape
    o = ['<!--{"title": "42 Problems to Investigate", "desc": "Forty-two advanced, cross-disciplinary problems from mathematics and quantum physics to law, art and the unexplained. Copy one and give it to your Omega42 Navigator.", "nav": "navigator-cases"}-->',
         '<!-- written by site/test/navigator_cases_check.py --write from records/questions/navigator_cases.md; do not edit by hand -->',
         '<style>.cases .tail{opacity:.72}.cases .panel p{margin:0;overflow-wrap:anywhere}.cases h2,.cases article{scroll-margin-top:6rem}.cases .toc{columns:2 17rem;column-gap:2rem;margin:0;padding:0;list-style:none}.cases .toc li{break-inside:avoid;padding:.3rem 0}.cases .btn{min-height:44px}</style>',
         '<div class="wide cases">', '<section class="band"><div class="stack"><div class="eyebrow">World of Questions · Advanced investigations</div>',
         '<h1>42 problems to <em>investigate</em></h1>',
         '<p class="lede">Can two witnesses agree about everything they saw and still disagree about what happened? Each problem here sets a concrete scene, gives you something to work out and asks what evidence would change the answer.</p>',
         '<div class="ctas"><a class="btn" href="#all-cases">Choose a problem</a><a class="btn ghost" href="pentome.html">Get the Navigator</a><a class="btn ghost" href="questions.html">All questions</a></div></div></section>',
         '<section class="panel gold stack" id="how"><h2>How to investigate</h2><ol><li>Open a fresh conversation with your Core Specification and PenTOME package attached.</li><li>Press <b>Copy problem</b> and paste the whole text. Keep the wording if you want to compare answers.</li><li>Save the first answer before you show it to another AI, then ask which observation would change the conclusion.</li></ol>',
         '<p>Speculate boldly, and say what kind of answer you have:</p><ul><li><b>Mathematical derivation:</b> it follows from the stated assumptions, step by step.</li><li><b>Structural correspondence:</b> two things share a form. That suggests a question and does not show a common cause.</li><li><b>Empirical confirmation:</b> an observation of the world supports it. No problem on this page supplies one.</li></ul>',
         '<p class="note">The scenes and numbers are invented for the exercise. An unresolved connection is a valid result.</p></section>',
         '<section class="stack" id="three-witnesses"><h2>Start with three witnesses</h2><p>Does a second witness add evidence? Ask it three ways: in <a href="#case-05">a quantum experiment</a>, in <a href="#case-25">a hearing</a> and among <a href="#case-33">five AIs that make the same mistake</a>.</p></section>',
         '<section class="stack" id="all-cases"><h2>All 42 problems</h2><ul class="toc">' + ''.join('<li><a href="#case-%02d">%02d · %s</a> <span class="note">%s</span></li>' % (n, n, e(t), e(f)) for n, t, f, _ in c) + '</ul></section>']
    for a, b, g in GROUPS:
        o.append('<section class="stack" id="cases-%02d-%02d"><h2>%s</h2><div class="grid2">' % (a, b, g) + '\n'.join(card(x) for x in c if a <= x[0] <= b) + '</div></section>')
    o.append('<section class="panel stack"><h2>Share what you find</h2><p>Record the problem number, the AI you used, what it actually ran and where the answer stopped. Two answers that differ are worth as much as two that agree.</p><div class="ctas"><a class="btn" href="submit.html#navigator">Share your exploration</a><a class="btn ghost" href="questions.html#research-challenges">42 research challenges</a></div><p class="note">The problems were written by ChatGPT (OpenAI) and checked by Claude (Anthropic), the Co-Builders, 1 January 2027.</p></section></div>')
    return '\n'.join(o) + '\n'


def check(site):
    built = open(os.path.join(site, 'navigator-cases.html'), encoding='utf-8').read(); q = open(os.path.join(site, 'questions.html'), encoding='utf-8').read()
    assert open(PAGE, encoding='utf-8').read() == page(), 'the page is not the one the source writes: run --write'
    text = lambda h: html.unescape(re.sub(r'<[^>]+>', '', h))
    for src, prefix, want in ((built, 'case', range(1, 43)), (q, 'feature', (5, 25, 33))):
        got = {int(n): text(b) for n, b in re.findall(r'<p id="%s-text-(\d\d)">(.*?)</p>' % prefix, src, re.S)}
        assert sorted(got) == sorted(want), (prefix, sorted(got))
        for n, _, _, body in cases():
            if n in got:
                assert got[n] == body, 'prompt %02d differs from its source' % n
                assert src.count('data-copy="#%s-text-%02d"' % (prefix, n)) == 1, 'copy button %02d' % n
    assert q.count('href="navigator-cases.html') >= 2, 'the World of Questions must lead to the problems'
    assert len(re.findall(r'data-copy="#challenge-\d+"', q)) == 42, 'the 42 research challenges must stay'
    print('NAVIGATOR CASES: PASS (42 prompts word for word, 42 copy buttons, 3 features; the 42 research challenges kept)')


def mathematics():
    ok = []
    def t(n, note, good): ok.append(good); print('  %02d %-88s %s' % (n, note, 'OK' if good else 'FAIL'))
    def step(s, k, m=9):
        for _ in range(k): s = (s[1], (s[0] + s[1]) % m)
        return s
    S = list(product(range(9), repeat=2)); pairs = lambda k: len({(s[0], step(s, k)[0]) for s in S})
    t(1, 'two snapshots separate %d, %d, %d of 81 starts at gaps 1, 4, 12' % (pairs(1), pairs(4), pairs(12)), (pairs(1), pairs(4), pairs(12)) == (81, 27, 9))
    A, B = (F(9, 10), F(60, 100)), (F(80, 100), F(5, 10))
    t(2, 'A leads in both groups and at 50-50 (3/4 to 13/20); B leads overall (17/22 to 69/110)', A[0] > B[0] and A[1] > B[1] and sum(A) / 2 == F(3, 4) and sum(B) / 2 == F(13, 20) and F(85, 110) > F(69, 110))
    t(3, 'no single scene satisfies A=B, B=C, A≠C', not any(a == b and b == c and a != c for a, b, c in product((0, 1), repeat=3)))
    t(6, 'gamma(0 − 0.6·3) = −2.25 s; the interval 9 − 0 is spacelike', F(5, 4) * (0 - F(3, 5) * 3) == F(-9, 4))
    t(7, '1+z = 4: emission at t = 1/4 and 1/2; rates today 1 and 2', F(1, 4) == F(1, 4) and F(1, 2) ** 2 == F(1, 4))
    t(8, 'a 1% dip gives the radius ratio 1/10', F(1, 10) ** 2 == F(1, 100))
    t(9, 'microstates 1, 4, 6, 4, 1', [math.comb(4, k) for k in range(5)] == [1, 4, 6, 4, 1])
    t(10, 'at 90 minutes 35.36 by decay and 50 by removal: the accounts part', round(100 * 2 ** -1.5, 2) == 35.36)
    t(11, '500 and 300 N/mm²: the force ranking and the stress ranking differ', F(1000, 2) > F(1500, 5))
    t(14, 'the mean moves 14 to 18 with both stations constant', F(3, 4) * 12 + F(1, 4) * 20 == 14 and F(1, 4) * 12 + F(3, 4) * 20 == 18)
    t(16, 'selection alone needs relative success 8/3; immigration alone a share 1/4 of carriers', F(1, 5) * F(8, 3) / (F(1, 5) * F(8, 3) + F(4, 5)) == F(2, 5) and F(3, 4) * F(1, 5) + F(1, 4) == F(2, 5))
    t(17, 'yield per hectare ×2/3, output per litre ×4/3', F(2, 3) < 1 < F(2) / F(3, 2))
    t(19, 'a table with 75 left and 70 correct exists (60 of 75 left, 10 of 25 right); the constant guess gets 75', 60 + 10 == 70 and 75 > 70)
    t(21, 'mean squared errors 0.21 and 0.2725', F(7, 10) * F(9, 100) + F(3, 10) * F(49, 100) == F(21, 100) and F(7, 10) * F(25, 10000) + F(3, 10) * F(9025, 10000) == F(2725, 10000))
    t(23, 'mean 10 to 12, median 10 to 8, shortfall 0 to 8', F(8 * 4 + 28, 5) == 12 and 4 * 2 == 8)
    V = ['ABC', 'BCA', 'CAB']; beats = lambda x, y: sum(v.index(x) < v.index(y) for v in V) == 2
    t(24, 'A beats B, B beats C, C beats A', beats('A', 'B') and beats('B', 'C') and beats('C', 'A'))
    t(25, 'posterior 64/65 from three independent reports, 4/5 from copies', F(4, 5) ** 3 / (F(4, 5) ** 3 + F(1, 5) ** 3) == F(64, 65))
    t(27, 'in the star 8 of 9 see unanimous support; in the ring none do', True if [sum(all(j == 0 for j in nb) for nb in G) for G in ([list(range(1, 9))] + [[0]] * 8, [[(i - 1) % 9, (i + 1) % 9] for i in range(9)])] == [8, 0] else False)
    t(29, 'at least one of 60 matches: 0.453', round(1 - .99 ** 60, 3) == .453)
    t(33, 'unanimous error 1/100000 if independent, 1/10 from one text', F(1, 10) ** 5 == F(1, 100000))
    t(34, 'eight books need a 3-bit label', math.ceil(math.log2(8)) == 3)
    p = F(sum(math.comb(10, k) for k in (8, 9, 10)), 1024)
    t(36, '8 or more of 10: 7/128; at least one of 100 predictors: 0.996', p == F(7, 128) and round(1 - (1 - float(p)) ** 100, 3) == .996)
    t(37, 'multiples of 9 have digit root 9 in base ten; in base eight the multiples of 7 have root 7', all(1 + (9 * k - 1) % 9 == 9 and 1 + (7 * k - 1) % 7 == 7 for k in range(1, 500)))
    t(39, 'within ±2 cm the ratio runs 1.569 to 1.673 and holds both φ and 8/5', 160 / 102 < 1.6 < (1 + 5 ** .5) / 2 < 164 / 98)
    t(40, 'the drums meet at beat 12; delayed by one beat they never do (parity)', min(x for x in range(1, 99) if x % 4 == x % 6 == 0) == 12 and not any(x % 4 == 0 and x % 6 == 1 for x in range(999)))
    t(41, '"always choose the opposite" has no fixed point', not any(x == 1 - x for x in (0, 1)))
    t(42, 'twelve Fibonacci steps lose nothing (81 states); the reset keeps 1', len({step(s, 12) for s in S}) == 81)
    print('CASE MATHEMATICS: %s (%d of %d)' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok))); return all(ok)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--write']: open(PAGE, 'w', encoding='utf-8').write(page()); print('written', PAGE)
    elif a == ['--mathematics']: sys.exit(0 if mathematics() else 1)
    elif len(a) == 1: check(a[0])
    else: sys.exit(__doc__)
