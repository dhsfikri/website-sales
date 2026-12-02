# Jana HTML untuk babak video dan poster V6 (Owner Penentuan)
import os, html
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'html')
os.makedirs(OUT, exist_ok=True)
A = '../../../assets'

BASE = """<!doctype html><html lang="ms"><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:%(H)spx;background:radial-gradient(120%% 60%% at 80%% 0%%,#145a43 0%%,#07291f 65%%);color:#f5fbf7;font-family:Inter,sans-serif;overflow:hidden;position:relative}
body.dark{background:#0b0f0d}
.c{position:absolute;left:70px;right:70px;top:%(T)spx;height:%(CH)spx;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;gap:34px}
.k{background:#ffd21f;color:#1d1400;font:900 34px Inter;letter-spacing:.1em;padding:12px 26px;border-radius:999px}
h1{font:900 104px/1.06 Inter;letter-spacing:-3px}
h1.m{font-size:92px;letter-spacing:-2px}
h1.s{font-size:76px;letter-spacing:-1.5px}
em{font-style:normal;color:#ffd21f}
.red{color:#ff6b5b}
.sub{font:600 44px/1.35 Inter;color:#c2dccf}
.fine{position:absolute;left:0;right:0;bottom:%(FB)spx;text-align:center;font:500 24px Inter;color:#8fb5a4}
.big{font:900 240px/1 Inter;letter-spacing:-8px}
.big.w{font-size:190px;letter-spacing:-6px}
.cal{background:#f5fbf7;color:#132;border-radius:28px;padding:34px 40px;width:860px;box-shadow:0 24px 60px rgba(0,0,0,.5)}
.cal .h{font:900 44px Inter;color:#07291f;margin-bottom:18px;text-align:left}
.cal .g{display:grid;grid-template-columns:repeat(7,1fr);gap:10px}
.cal .d{font:700 34px Inter;height:74px;display:flex;align-items:center;justify-content:center;border-radius:14px;color:#244}
.cal .x{color:#c33;text-decoration:line-through;opacity:.55}
.cal .o{outline:6px solid #e5392b;border-radius:50%%;color:#e5392b;font-weight:900}
.cal .w{font:800 24px Inter;color:#6a8;height:40px}
.note{font:800 36px Inter;color:#e5392b;margin-top:14px}
.bar{width:860px;text-align:left}
.bar .l{font:700 36px Inter;color:#c2dccf;margin-bottom:16px;display:flex;justify-content:space-between}
.bar .t{height:64px;background:#14533f;border-radius:999px;overflow:hidden;border:2px solid #2f6b56}
.bar .f{height:100%%;background:linear-gradient(90deg,#ff8a7a,#e5392b);border-radius:999px}
.wa{width:880px;background:#0b141a;border-radius:30px;padding:30px;display:flex;flex-direction:column;gap:18px;box-shadow:0 24px 60px rgba(0,0,0,.5)}
.wa .who{font:800 30px Inter;color:#8696a0;text-align:left;padding-left:8px}
.b{max-width:88%%;padding:24px 30px;border-radius:24px;font:500 44px/1.35 Inter;text-align:left;position:relative}
.b.in{background:#202c33;color:#e9edef;align-self:flex-start;border-top-left-radius:6px}
.b.out{background:#005c4b;color:#e9edef;align-self:flex-end;border-top-right-radius:6px}
.b .tm{display:block;text-align:right;font:500 22px Inter;color:#8696a0;margin-top:6px}
.b .tk{color:#53bdeb}
.vs{width:900px;display:flex;flex-direction:column;gap:26px;text-align:left}
.vs .r{border-radius:26px;padding:28px 32px;font:600 44px/1.35 Inter}
.vs .r b{display:block;font:900 28px Inter;letter-spacing:.08em;margin-bottom:10px}
.vs .no{background:#3a1d1a;border:3px solid #e5392b}.vs .no b{color:#ff8a7a}
.vs .ok{background:#123f30;border:3px solid #ffd21f}.vs .ok b{color:#ffd21f}
.list{width:880px;display:flex;flex-direction:column;gap:18px;text-align:left}
.list div{background:#14533f;border:2px solid #2f6b56;border-radius:22px;padding:24px 28px;font:700 42px Inter;display:flex;gap:22px;align-items:center}
.list div span{background:#ffd21f;color:#1d1400;font:900 28px Inter;padding:8px 16px;border-radius:999px;white-space:nowrap}
.phone{font:600 76px/1.3 Inter;letter-spacing:-1px;color:#e9edef;text-align:left;width:880px}
.phone .meta{font:600 32px Inter;letter-spacing:0;color:#6b7b74;margin-bottom:26px}
.nums{display:flex;flex-direction:column;gap:6px}
.nums div{font:900 96px/1.1 Inter;letter-spacing:-3px}
.nums small{display:block;font:700 36px Inter;color:#c2dccf;letter-spacing:0;margin-top:-4px;margin-bottom:12px}
.pk{display:flex;gap:16px;width:100%%}
.pk div{flex:1;background:#14533f;border:2px solid #2f6b56;border-radius:20px;padding:16px 10px;text-align:center}
.pk div.on{border-color:#ffd21f;background:#1a5e47}
.pk b{display:block;font:900 44px Inter;color:#ffd21f}.pk small{font:700 24px Inter;color:#c2dccf}
.cta{align-self:stretch;text-align:center;background:#ffd21f;color:#1d1400;font:900 40px Inter;padding:24px;border-radius:999px}
.logo{height:42px;background:#0b3b2c;padding:10px 18px;border-radius:999px;border:1px solid #2f6b56;box-sizing:content-box}
</style></head><body class="%(BC)s">%(BODY)s</body></html>"""

def page(name, body, H=1920, dark=False, fine='', poster=False):
    # kandungan 9:16 diletak dalam jalur 4:5 (y 285..1635) supaya boleh dipotong ke 4:5
    if H == 1920 and poster: T, CH, FB = 170, 1610, 90
    elif H == 1920: T, CH, FB = 300, 1320, 300
    else: T, CH, FB = 60, 1230, 18
    f = f'<p class="fine">{fine}</p>' if fine else ''
    with open(os.path.join(OUT, name + '.html'), 'w') as fh:
        fh.write(BASE % dict(H=H, T=T, CH=CH, FB=FB, BC='dark' if dark else '', BODY=f'<div class="c">{body}</div>{f}'))

def cal(cross_to=0, circle=None, note=''):
    # Disember 2026 bermula hari Selasa
    wd = ''.join(f'<div class="d w">{d}</div>' for d in ['I','S','R','K','J','S','A'])
    cells = '<div class="d"></div>'
    for d in range(1, 32):
        cls = 'd'
        if d <= cross_to: cls += ' x'
        if circle == d: cls += ' o'
        cells += f'<div class="{cls}">{d}</div>'
    n = f'<div class="note">{note}</div>' if note else ''
    return f'<div class="cal"><div class="h">Disember 2026</div><div class="g">{wd}{cells}</div>{n}</div>'

def wa(who, msgs):
    m = ''.join(f'<div class="b {d}">{t}<span class="tm">{tm}{" <span class=tk>✓✓</span>" if d=="out" else ""}</span></div>' for d, t, tm in msgs)
    return f'<div class="wa"><div class="who">{who}</div>{m}</div>'

def vs(no, ok):
    return f'<div class="vs"><div class="r no"><b>❌ AYAT BIASA</b>{no}</div><div class="r ok"><b>✅ AYAT YANG BUAT ORANG BERGERAK</b>{ok}</div></div>'

DISC = '*Bahan latihan, bukan jaminan pendapatan'
SCEN = '*Contoh senario'

# ---------- K1 · Gaji Staf ----------
K1 = [
 ('<span class="k">OWNER TANGGUNG TIM</span><h1>7 haribulan <em>gaji staf.</em></h1><p class="sub">Sales bulan ni baru separuh.</p>', 2.4, False, SCEN),
 (cal(0, 7, '7 Dis · Gaji staf'), 2.0, False, ''),
 ('<div class="bar"><div class="l"><span>Sales Disember</span><span class="red">48%</span></div><div class="t"><div class="f" style="width:48%"></div></div></div><h1 class="m">Iklan jalan. Enquiry masuk.<br><em>Duit tak masuk.</em></h1>', 2.6, False, SCEN),
 (wa('Staf · 9:47 PM', [('in','Boss, prospek semalam senyap lagi','9:41 PM'),('in','Yang tanya harga tu kata nanti dia fikir dulu','9:47 PM')]), 2.6, False, SCEN),
 ('<h1 class="m">Masalahnya bukan tim.</h1><h1 class="m"><em>Masalahnya ayat yang tim guna.</em></h1>', 2.2, False, ''),
 (vs('“Harga RM350. Nak ambil?”', '“Ada 2 pilihan ikut bajet: RM350 atau RM520 (siap servis susulan). Yang mana lebih sesuai untuk puan?”'), 3.8, False, ''),
]
K1_END = ('SATU SET UNTUK SELURUH TIM', 'Tim boleh guna <em>esok pagi.</em>', 'Skrip harga, “nanti saya fikir” & follow up. Copy-paste terus.')

# ---------- N1 · Duit Simpanan ----------
N1 = [
 ('<div class="phone"><div class="meta">Nota · 1:14 AM</div>Bulan ni saya bayar gaji staf guna <em>duit simpanan sendiri.</em></div>', 2.8, True, SCEN),
 ('<div class="phone"><div class="meta">Nota · 1:15 AM</div>Bulan depan, simpanan tu <span class="red">dah tak ada.</span></div>', 2.2, True, SCEN),
 ('<h1 class="m">Enquiry ada.<br>Chat masuk tiap hari.</h1><h1 class="m">Yang tak ada: <em>ayat yang buat orang bayar.</em></h1>', 2.8, False, ''),
 (vs('“Ok puan, nanti inform saya ya.”', '“Boleh puan. Supaya senang puan fikir, yang paling buat puan ragu sekarang: harga, atau masa?”'), 3.8, False, ''),
 ('<h1 class="m">Sebelum simpanan habis,</h1><h1 class="m"><em>betulkan ayat closing dulu.</em></h1>', 2.2, False, ''),
]
N1_END = ('SEBELUM SIMPANAN HABIS', 'Enquiry ada. <em>Betulkan ayat closing.</em>', 'Skrip harga, “nanti saya fikir” & jadual follow up Hari 1–35.')

# ---------- N2 · Duit Terbakar ----------
N2 = [
 ('<span class="k">BULAN NI</span><div class="big w">RM3,000</div><h1 class="s">habis untuk iklan.</h1>', 2.0, False, SCEN),
 ('<div class="big">214</div><h1 class="s">orang tanya harga.</h1>', 1.8, False, SCEN),
 ('<div class="big red">6</div><h1 class="s">je yang bayar.</h1>', 2.0, False, SCEN),
 ('<h1 class="m">208 orang lagi?</h1><h1 class="m"><em>Masih dalam WhatsApp.</em></h1><p class="sub">Mereka dah tanya. Mereka berminat.<br>Yang hilang: apa berlaku LEPAS tanya harga.</p>', 3.0, False, SCEN),
 ('<h1 class="s">Jangan tambah bajet iklan dulu.<br><em>Hidupkan semula chat lama.</em></h1>' + wa('Contoh mesej', [('out','Salam puan, minggu lepas puan ada tanya pasal pakej kami. Saya nak pastikan puan dapat jawapan yang puan perlukan. Boleh saya tahu, apa yang buat puan masih fikir?','10:02 AM')]), 4.2, False, ''),
]
N2_END = ('DUIT PALING CEPAT BULAN NI', 'Ada dalam <em>chat lama.</em>', 'Skrip hidupkan semula prospek senyap + jadual follow up Hari 1–35.')

# ---------- N4 · 29 Hari ----------
N4 = [
 ('<span class="k">TINGGAL</span><div class="big">29 hari</div><h1 class="m">sebelum 2026 <em>tutup buku.</em></h1>', 2.4, False, ''),
 (cal(2, 31, '31 Dis · Tutup buku 2026'), 2.2, False, ''),
 ('<h1 class="m">Disember tentukan 2027 bermula</h1><h1 class="m"><em>dengan yakin,</em> atau <span class="red">dengan hutang.</span></h1>', 2.8, False, ''),
 ('<h1 class="s">29 hari cukup, kalau mula <em>minggu ni:</em></h1><div class="list"><div><span>Hari 1</span>Hidupkan semula chat lama</div><div><span>Hari 2</span>Betulkan cara bagi harga</div><div><span>Hari 3</span>Jawab “nanti saya fikir”</div><div><span>Hari 4</span>Follow up tanpa memaksa</div><div><span>Hari 5–7</span>Ulang, ukur, ulang</div></div>', 4.2, False, ''),
]
N4_END = ('29 HARI LAGI', 'Mula <em>minggu ni.</em>', 'Semua skrip untuk 5 langkah ni ada dalam ebook saya.')


# ---------- N3 · Staf Tanya ----------
N3 = [
 ('<h1 class="s">Staf tanya saya:</h1>' + wa('Staf · 11:08 PM', [('in','Boss, tahun depan kita masih ada kerja tak?','11:08 PM')]), 2.8, False, SCEN),
 ('<div class="phone"><div class="meta">11:09 PM</div>Saya taip.. padam..<br>taip balik.. <span class="red">padam lagi.</span></div>', 2.4, True, SCEN),
 ('<h1 class="m">Jawapan paling jujur:</h1><h1 class="m"><em>closing bulan ni.</em></h1>', 2.2, False, ''),
 (vs('“Puan, macam mana? Jadi ambil?”', '“Puan, saya tak nak puan terlepas slot hujung tahun. Kalau puan masih nak, saya boleh hold sampai Jumaat. Kalau tak, saya faham.”'), 3.8, False, ''),
 ('<h1 class="m">Bagi tim skrip yang sama.</h1><h1 class="m"><em>Mula esok.</em></h1>', 2.0, False, ''),
]
N3_END = ('SATU SET UNTUK SELURUH TIM', 'Bagi tim skrip yang sama, <em>mula esok.</em>', 'Skrip harga, “nanti saya fikir” & follow up. Satu set, seluruh tim.')

# ---------- N5 · Surat Berhenti ----------
N5 = [
 ('<div class="phone"><div class="meta">Nota · 11:52 PM</div>Surat berhenti untuk 2 staf <span class="red">dah siap.</span></div>', 2.8, True, SCEN),
 ('<div class="phone"><div class="meta">Nota · 11:53 PM</div>Saya belum sampai hati <em>nak bagi.</em></div>', 2.4, True, SCEN),
 (wa('Staf · 11:58 PM', [('in','Boss, esok saya follow up lagi semua prospek tu 💪','11:58 PM')]), 2.4, False, SCEN),
 ('<h1 class="m">Sebelum bagi surat tu,</h1><h1 class="m"><em>bagi tim ayat closing dulu.</em></h1>', 2.4, False, ''),
 (vs('“Salam, ada update?”', '“Salam puan, saya ada simpan 1 contoh hasil client yang situasi dia sama macam puan. Nak saya share?”'), 3.8, False, ''),
]
N5_END = ('SEBELUM BAGI SURAT TU', 'Bagi tim <em>ayat closing dulu.</em>', 'Satu set untuk seluruh tim. Copy-paste esok pagi.')


# ---------- N7 · AI vs Ayat Manusia ----------
N7_CHAT = wa('Chat customer · dibalas AI', [('in','Berapa harga?','9:02 PM'),('out','Harga RM350. Ada apa-apa lagi boleh saya bantu? 😊','9:02 PM')])
N7 = [
 ('<span class="k">DAH PASANG AI</span><h1>Chat dibalas <em>24 jam.</em></h1>', 2.2, False, SCEN),
 (N7_CHAT + '<p class="sub">✓✓ Dibaca. <span class="red">Tiada balasan.</span></p>', 2.8, False, SCEN),
 ('<h1>Tapi duit</h1><h1><span class="red">tetap tak masuk.</span></h1>', 2.0, False, SCEN),
 ('<h1 class="m">AI tu laju.</h1><h1 class="m"><em>Tapi dia cuma ulang ayat yang awak bagi.</em></h1>', 2.4, False, ''),
 (vs('“Harga RM350.”', '“Ada 2 pilihan ikut bajet: RM350 atau RM520 (siap servis susulan). Yang mana lebih sesuai untuk puan?”'), 3.8, False, ''),
 ('<h1 class="m">Guna AI atau staf,</h1><h1 class="m"><em>ayatnya kena betul dulu.</em></h1>', 2.0, False, ''),
]
N7_END = ('AYAT DULU, BARU LAJU', 'Guna AI atau staf, <em>ayat kena betul dulu.</em>', 'Skrip harga, “nanti saya fikir” & follow up. Boleh terus masuk dalam chatbot.')

CONCEPTS = {'K1': (K1, K1_END), 'N1': (N1, N1_END), 'N2': (N2, N2_END), 'N4': (N4, N4_END), 'N3': (N3, N3_END), 'N5': (N5, N5_END), 'N7': (N7, N7_END)}

ENDCSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'video-bukti', 'endcard-C-916.html')).read()

def endcard(key, kicker, h1, sub, fmt):
    src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'video-bukti', f'endcard-C-{fmt}.html')).read()
    src = src.replace('../../assets', A)
    src = src.replace('UBAH CARA BAGI HARGA', kicker)
    src = src.replace('Berhenti hantar harga <span>sehelai-sehelai.</span>', h1.replace('<em>', '<span>').replace('</em>', '</span>'))
    src = src.replace('Skrip letak harga & susun pakej ada dalam Ebook 2026.', sub)
    with open(os.path.join(OUT, f'{key}-end-{fmt}.html'), 'w') as fh: fh.write(src)

# ---------- Poster ----------
POSTER = {
 'K1': ('OWNER TANGGUNG TIM', '7 haribulan <em>gaji staf.</em> Sales bulan ni baru separuh.', 'Masalahnya bukan tim. <b>Masalahnya ayat yang tim guna.</b>', cal(0, 7, '7 Dis · Gaji staf'), 'Satu set untuk seluruh tim · RM99'),
 'N1': ('NOTA 1:14 PAGI', 'Bulan ni saya bayar gaji staf guna <em>duit simpanan sendiri.</em>', 'Enquiry ada. <b>Yang tak ada: ayat yang buat orang bayar.</b>', '', 'Betulkan ayat closing · dari RM37'),
 'N2': ('BULAN NI', 'RM3,000 iklan. 214 tanya harga. <span class="red">6 je bayar.</span>', '208 orang lagi masih dalam WhatsApp. <b>Jangan tambah bajet iklan dulu.</b>', '', 'Skrip hidupkan chat lama · dari RM37'),
 'N3': ('STAF TANYA SAYA', '“Boss, tahun depan kita <em>masih ada kerja tak?</em>”', 'Jawapan paling jujur: <b>closing bulan ni.</b>', '', 'Satu set untuk seluruh tim · RM99'),
 'N5': ('NOTA 11:52 MALAM', 'Surat berhenti untuk 2 staf dah siap. <em>Saya belum sampai hati nak bagi.</em>', 'Sebelum bagi surat tu, <b>bagi tim ayat closing dulu.</b>', '', 'Satu set untuk seluruh tim · RM99'),
 'N7': ('DAH PASANG AI', 'Chat dibalas 24 jam. <span class="red">Tapi duit tetap tak masuk.</span>', 'AI cuma ulang ayat yang awak bagi. <b>Betulkan ayatnya dulu.</b>', 'N7CHAT', 'Dari RM37'),
 'N4': ('TINGGAL 29 HARI', '29 hari sebelum 2026 <em>tutup buku.</em>', 'Disember tentukan 2027 bermula <b>dengan yakin, atau dengan hutang.</b>', cal(2, 31, '31 Dis · Tutup buku 2026'), 'Mula minggu ni · dari RM37'),
}
PK = '<div class="pk"><div><b>RM37</b><small>Asas</small></div><div><b>RM67</b><small>Toolkit</small></div><div class="on"><b>RM99</b><small>Semua 15 ebook</small></div></div><div class="cta">Tekan DAPATKAN TAWARAN ↓</div>'

def poster(key, fmt):
    k, h, s, vis, badge = POSTER[key]
    if vis == 'N7CHAT': vis = N7_CHAT.replace('class="wa"', 'class="wa" style="transform:scale(%s);margin:%s 0"' % (('.62','-70px') if fmt=='45' else ('.9','-20px')))
    H = 1920 if fmt == '916' else 1350
    if fmt == '45' and vis: vis = vis.replace('class="cal"', 'class="cal" style="transform:scale(.52);margin:-178px 0"')
    if fmt == '916' and vis: vis = vis.replace('class="cal"', 'class="cal" style="transform:scale(.85);margin:-50px 0"')
    hc = 'm' if fmt == '916' else 's'
    body = f'<img class="logo" src="{A}/logo-sirdharma.png"><span class="k">{k}</span><h1 class="{hc}">{h}</h1>{vis}<p class="sub">{s.replace("<b>","<b style=\'color:#ffd21f\'>")}</p>{PK}'
    fine = (SCEN + ' · ' if key in ('N1','N2','K1','N3','N5','N7') else '') + DISC
    page(f'{key}-poster-{fmt}', body, H=H, dark=(key in ('N1','N5')), fine=fine, poster=True)

for key, (scenes, end) in CONCEPTS.items():
    for i, (body, dur, dark, fine) in enumerate(scenes):
        page(f'{key}-s{i+1}', body, dark=dark, fine=fine)
    for fmt in ('916', '45'):
        endcard(key, *end, fmt)
        poster(key, fmt)

# senarai tempoh babak untuk build.sh
with open(os.path.join(OUT, 'durations.txt'), 'w') as fh:
    for key, (scenes, _) in CONCEPTS.items():
        fh.write(key + ' ' + ' '.join(str(d) for _, d, _, _ in scenes) + '\n')
print('ok')
