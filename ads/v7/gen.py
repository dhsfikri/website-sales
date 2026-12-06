# V7 · Founder angka · video laju (3 saat pertama = 4 potongan pantas)
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, '..', 'v6', 'gen.py')).read()
ns = {'__file__': os.path.join(HERE, '..', 'v6', 'gen.py')}
exec(src.split('def page')[0].replace("os.makedirs(OUT, exist_ok=True)", ""), ns)
BASE, A = ns['BASE'], ns['A']
OUT = os.path.join(HERE, 'html'); os.makedirs(OUT, exist_ok=True)
EXTRA = """<style>
.mega{font:900 300px/0.95 Inter;letter-spacing:-12px}
.mega.s{font-size:230px;letter-spacing:-9px}
.punch{font:900 120px/1.02 Inter;letter-spacing:-4px}
.box{display:flex;gap:24px;width:900px}.box div{flex:1;background:#14533f;border:3px solid #2f6b56;border-radius:26px;padding:28px 10px}
.box small{display:block;font:800 32px Inter;color:#c2dccf;margin-bottom:8px}.box b{font:900 130px Inter;color:#ffd21f}
.flow{font:900 96px/1.3 Inter;letter-spacing:-2px;color:#e9edef}.flow b{color:#ffd21f}
.end .cta{font-size:46px;padding:30px}
.cta.wa{background:#25d366;color:#04230f}
</style>"""

def page(name, body, H=1920, dark=False, fine=''):
    T, CH, FB = (300, 1320, 300) if H == 1920 else (60, 1230, 18)
    f = f'<p class="fine">{fine}</p>' if fine else ''
    h = BASE % dict(H=H, T=T, CH=CH, FB=FB, BC='dark' if dark else '', BODY=f'<div class="c">{body}</div>{f}')
    open(os.path.join(OUT, name + '.html'), 'w').write(h.replace('</head>', EXTRA + '</head>'))

def wa(who, msgs):
    m = ''.join(f'<div class="b {d}">{t}<span class="tm">{tm}{" <span class=tk>✓✓</span>" if d=="out" else ""}</span></div>' for d, t, tm in msgs)
    return f'<div class="wa"><div class="who">{who}</div>{m}</div>'

SCEN = '*Contoh senario'
LOGO = f'<img class="logo" src="{A}/logo-sirdharma.png">'
END_WEB = LOGO + '<h1 class="m">Kira sendiri.<br><em>30 saat.</em></h1><p class="sub">Masukkan enquiry, yang bayar & harga produk.<br>Nampak berapa jualan tertinggal dalam chat.</p><div class="cta">Tekan KETAHUI LAGI ↓</div>'
END_WA = LOGO + '<h1 class="m">Hantar 3 nombor tu.<br><em>Kami kira dengan awak.</em></h1><p class="sub">Berapa lead masih boleh diselamatkan bulan ni.</p><div class="cta wa">Tekan WHATSAPP ↓</div>'

# (html, saat, gelap, nota). 4 babak pertama = 3 saat pertama.
V = {
'T1': [
 ('<span class="k">JUJUR DENGAN SAYA</span><div class="mega s">Jujur.</div>', 0.6, True, ''),
 ('<div class="punch">Team awak <em>follow up</em> tak hari ni?</div>', 0.8, True, ''),
 ('<div class="punch">Lead <span class="red">bulan lepas?</span></div>', 0.8, True, ''),
 (wa('Chat prospek · 12 Nov', [('in','Ok, nanti saya fikir dulu ya','12 Nov')]) + '<p class="sub"><span class="red">Tiada mesej sejak tu.</span></p>', 0.9, False, SCEN),
 ('<h1 class="s">Kira 3 nombor:</h1><div class="list"><div><span>1</span>Lead masuk bulan lepas</div><div><span>2</span>Berapa yang bayar</div><div><span>3</span>Yang di-follow up lebih sekali</div></div>', 2.2, False, ''),
 ('<h1 class="m">Nombor ketiga tu <em>jarang dikira.</em></h1><p class="sub">Itulah lead paling dekat dengan duit.</p>', 2.0, False, ''),
 (END_WEB, 3.2, False, ''),
],
'T2': [
 ('<span class="k">BULAN NI</span><div class="mega s" style="font-size:200px">Berapa?</div>', 0.6, True, ''),
 ('<div class="punch">Berapa orang <em>tanya harga?</em></div>', 0.8, True, ''),
 ('<div class="punch">Berapa yang <span class="red">bayar?</span></div>', 0.8, True, ''),
 ('<div class="box"><div><small>TANYA HARGA</small><b>?</b></div><div><small>BAYAR</small><b>?</b></div></div>', 0.9, False, ''),
 ('<h1 class="m">Angka iklan awak tahu.</h1><h1 class="m"><em>Angka closing?</em></h1>', 2.2, False, ''),
 ('<h1 class="m">Beza dua nombor tu =</h1><h1 class="m"><em>jualan yang tertinggal dalam chat.</em></h1>', 2.0, False, ''),
 (END_WEB, 3.2, False, ''),
],
'T3': [
 ('<div class="mega">100</div><h1 class="s">enquiry.</h1>', 0.6, True, SCEN),
 ('<div class="mega red">3</div><h1 class="s">bayar.</h1>', 0.7, True, SCEN),
 ('<div class="mega">97?</div><h1 class="s"><em>pergi mana?</em></h1>', 0.9, True, SCEN),
 (wa('Chat prospek', [('in','Nanti saya fikir dulu ya','10:14 PM'),('out','Ok puan 😊','10:15 PM')]), 0.8, False, SCEN),
 ('<h1 class="m">Mereka dah tanya.<br>Dah tahu harga.</h1><h1 class="m"><em>Cuma tiada siapa tanya semula.</em></h1>', 2.2, False, ''),
 ('<h1 class="m">3 je lagi dari 97 tu bayar,</h1><h1 class="m"><em>jualan naik 2 kali.</em></h1><p class="sub">Bajet iklan sama.</p>', 2.0, False, SCEN),
 (END_WEB, 3.2, False, ''),
],
'T4': [
 ('<span class="k">KOS SATU ENQUIRY</span><div class="mega s">RM10</div>', 0.6, True, SCEN),
 ('<span class="k">KOS SATU CUSTOMER</span><div class="mega s red">RM333</div>', 0.8, True, SCEN),
 ('<div class="punch">Beza tu hilang <em>dekat mana?</em></div>', 0.8, True, ''),
 ('<div class="flow">RM1,000 iklan<br>→ <b>100</b> enquiry<br>→ <span class="red">3</span> bayar</div>', 0.9, False, SCEN),
 ('<h1 class="m">Bukan dekat iklan.</h1><h1 class="m"><em>Dekat apa jadi lepas customer tanya harga.</em></h1>', 2.2, False, ''),
 ('<h1 class="m">Sebelum tambah bajet,</h1><h1 class="m"><em>kira dulu angka ni.</em></h1>', 2.0, False, ''),
 (END_WEB, 3.2, False, ''),
],
'R5': [
 (wa('Chat prospek · 12 Nov', [('in','Nanti saya PM semula ya','12 Nov')]), 0.7, True, SCEN),
 ('<div class="mega s red">24 hari.</div><h1 class="s">Senyap.</h1>', 0.7, True, SCEN),
 ('<div class="punch">Jujur: lead ni, <em>siapa follow up?</em></div>', 0.8, True, ''),
 ('<span class="k">HANTAR 3 NOMBOR</span><div class="mega s">1 · 2 · 3</div>', 0.8, True, ''),
 ('<div class="list"><div><span>1</span>Lead masuk bulan lepas</div><div><span>2</span>Berapa yang bayar</div><div><span>3</span>Yang di-follow up lebih sekali</div></div>', 2.2, False, ''),
 ('<h1 class="m">Lead yang tak di-follow up</h1><h1 class="m">= <em>duit iklan yang belum balik.</em></h1>', 2.0, False, ''),
 (END_WA, 3.2, False, ''),
],
}
POSTER = {
 'T1': ('JUJUR DENGAN SAYA', 'Team awak <em>follow up</em> tak hari ni? Lead <span class="red">bulan lepas?</span>', 'Kira 3 nombor: lead masuk, yang bayar, <b>yang di-follow up lebih sekali.</b>', 'Kira sendiri · Tekan KETAHUI LAGI ↓', ''),
 'T2': ('BULAN NI', 'Berapa orang <em>tanya harga?</em> Berapa yang <span class="red">bayar?</span>', 'Beza dua nombor tu = <b>jualan yang tertinggal dalam chat.</b>', 'Kira sendiri · Tekan KETAHUI LAGI ↓', ''),
 'T3': ('100 ENQUIRY · 3 BAYAR', '<span class="red">97 lagi</span> pergi mana?', 'Mereka dah tanya, dah tahu harga. <b>Cuma tiada siapa tanya semula.</b>', 'Kira sendiri · Tekan KETAHUI LAGI ↓', SCEN),
 'T4': ('KOS SATU CUSTOMER', 'Enquiry <em>RM10.</em> Customer <span class="red">RM333.</span>', 'Beza tu bukan dekat iklan. <b>Dekat apa jadi lepas tanya harga.</b>', 'Kira sendiri · Tekan KETAHUI LAGI ↓', SCEN),
 'R5': ('JUJUR', 'Lead bulan lepas, <em>siapa follow up?</em>', 'Hantar 3 nombor. <b>Kami kira berapa lead masih boleh diselamatkan.</b>', 'Tekan WHATSAPP ↓', SCEN),
}
DISC = '*Bahan latihan, bukan jaminan pendapatan'
for key, scenes in V.items():
    for i, (b, d, dk, fn) in enumerate(scenes):
        page(f'{key}-s{i+1}', b, dark=dk, fine=fn)
    k, h, s, cta, sc = POSTER[key]
    for fmt, H in (('916', 1920), ('45', 1350)):
        hc = 'punch' if fmt == '916' else 'm'
        tag = 'div' if hc == 'punch' else 'h1'
        ctac = 'cta wa' if key == 'R5' else 'cta'
        body = f'{LOGO}<span class="k">{k}</span><{tag} class="{hc}">{h}</{tag}><p class="sub">{s.replace("<b>","<b style=\'color:#ffd21f\'>")}</p><div class="{ctac}">{cta}</div>'
        page(f'{key}-poster-{fmt}', body, H=H, fine=(sc + ' · ' if sc else '') + DISC)
open(os.path.join(OUT, 'durations.txt'), 'w').write(''.join(k + ' ' + ' '.join(str(x[1]) for x in v) + '\n' for k, v in V.items()))
print('ok')
