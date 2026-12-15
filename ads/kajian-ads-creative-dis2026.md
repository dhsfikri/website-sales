# Kajian Ads: Apa Kita Ada, Apa Kita Kena Ada (15 Dis 2026)

> **Nota (15 Dis, lewat):** Fail ni audit untuk Ebook 2026. Fokus semasa ialah ebook baru **Sale Pertama dari Threads** (RM13.70). Pelan khas ada di [pelan-iklan-sale-pertama.md](pelan-iklan-sale-pertama.md). Soalan offer (Toolkit RM67 atau RM37) dalam fail ni berkait dengan Ebook 2026 sahaja.

Sumber data: akaun iklan Meta 1235454997962640 (angka sehingga 15 Dis), transaksi BCL 14 Nov hingga 15 Dis, repo ni, Meta Ad Library (MY), dan carian web. Angka dari blog vendor ditanda "rujukan kasar". Bukan data rasmi Meta.

---

## 1. Kedudukan sekarang (jujur, ikut nombor)

| Perkara | Nombor |
|---|---|
| Belanja iklan sejak 14 Nov | ~RM1,117 (11 kempen) |
| Jualan BCL sejak 14 Nov | RM973.70, 34 transaksi (termasuk test RM10 Sir, dan jualan bukan dari iklan) |
| Purata nilai order (AOV) | ~RM28.60 |
| Purchase yang Meta nampak (4 kempen Sales) | 9 |
| ROAS kasar kalau semua jualan dikira dari iklan | ~0.87 (belum untung) |

Dua perkara penting:

1. **AOV RM28.60 terlalu rendah.** Dengan AOV macam ni, iklan kena dapat Purchase bawah ~RM28 baru tak rugi. Toolkit RM67 beri ruang jauh lebih besar. Sebelum tambah bajet, offer kena betul dulu.
2. **Meta nampak 9 purchase, BCL ada 34.** Lebih kurang 25 jualan datang dari laluan yang iklan tak dapat kredit (chatbot WhatsApp, organik, direct). Maksudnya kita tak tahu iklan mana sebenarnya bawa duit. Ini masalah tracking, bukan masalah creative.

### Kempen Sales sejak 14 Nov

| Kempen | Belanja | Purchase | Kos/Purchase | ROAS Meta |
|---|---|---|---|---|
| 14Nov Minggu 1 (poster A-D) | RM190.78 | 1 | RM190.78 | 0.25 |
| 15Nov Bottom Retarget (Preview10+H1+E3) | RM98.50 | 2 | RM49.25 | 0.84 |
| 17Nov Carousel Value Owner Servis | RM84.88 | 3 | **RM28.29** | **1.76** |
| 25Nov MIDDLE Video Tips V2 | RM228.18 | 3 | RM76.06 | 0.95 |

Sample kecil (1 hingga 3 purchase setiap satu), jadi ini arah sahaja. Tapi satu benda jelas: **carousel "Value Owner Servis" paling murah**, dan poster minggu 1 paling mahal.

### Kempen yang tengah ON (semua Traffic, RM7 sehari setiap satu)

| Iklan | Belanja | CTR (semua klik) | CPC | LP view / klik link |
|---|---|---|---|---|
| T2 V7 "Berapa" | RM35.61 | 19.4% | RM0.06 | 246 / 337 |
| T3 V7 "97 pergi mana" | RM9.89 | 11.5% | RM0.09 | 44 / 64 |
| T1 V7 "Jujur" | RM6.58 | ~11% | ~RM0.09 | 15 / 22 |
| T4 V7 "RM10 vs RM333" | RM5.02 | 9.9% | RM0.12 | 19 / 25 |
| WA10 "Kos Customer RM500" | RM33.76 | 7.9% | RM0.16 | 64 / 123 |
| WA4 "Gaji Staf Separuh" | RM16.13 | 7.2% | RM0.12 | 52 / 85 |

Bacaan: hook jenis **angka dan kira** ("Berapa", "97 pergi mana", "RM10 vs RM333") dapat klik paling murah. Tapi belanja setiap iklan bawah RM40, jadi jangan kunci kesimpulan lagi. Dan kempen ni Traffic, bukan Purchase. Setakat ni 0 purchase direkod, **dan kempen retarget semua PAUSED**. Audience dibina, tapi tiada siapa menuai.

### Pesaing terus (Ad Library MY, iklan aktif)

- **Hakim Yusoff Channel** jalankan "Ebook Closing RM48" dalam sekurang-kurangnya 5 iklan berterusan sejak Sept sehingga sekarang. Kalau iklan hidup tiga bulan, kemungkinan besar dia untung dan Meta suka. Harga RM48 lawan Toolkit RM67 kita.
- Pesaing lain dalam carian itu kebanyakan servis run ads, bukan ebook closing.
- Link snapshot setiap iklan ada dalam Ad Library (cari "Hakim Yusoff Channel"). Saya tak boleh buka gambar dari sini, Sir kena tengok sendiri.

---

## 2. Apa kita dah ada (aset)

| Aset | Status |
|---|---|
| Produk | Ebook 2026 (RM37), Toolkit (RM67), bundle RM99, 17 item dalam BCL |
| Website / sales page | `index.html` (GitHub Pages) dan versi BCL `bcl/sales-page-bcl.html`. Pixel SirDharma 2026 jalan |
| Chatbot WhatsApp | WaKlaud "Dharma - Closing Ebook", stabil, fokus Toolkit RM67, follow up 3 rule |
| Creative statik | 4 poster minggu 1, 3 poster pakej, 3 poster follow up, 5 gambar testimoni, 9 gambar galeri Sir |
| Creative video | Siri video "T1-T7", "WA4", "WA10" dalam Meta (rakaman Sir). **Tiada satu pun dalam repo ni** |
| Skil | `poster-jualan`, `follow-up-whatsapp`, `humanizer`, skill ad-creative dan ads (plugin) |
| Retarget | Kempen retarget ada tapi PAUSED |

## 3. Apa yang belum ada (jurang)

| # | Jurang | Kenapa penting |
|---|---|---|
| 1 | **Offer tak selari.** Chatbot tolak Toolkit RM67, tapi `index.html` masih letak Ebook RM37 sebagai pilihan utama | AOV rendah, iklan kena jalan di bawah ~RM28 CPA |
| 2 | **Tracking iklan ke jualan lemah.** Meta 9 vs BCL 34. Pixel dataset: browser aktif hari ni, server event terakhir 4 Dis | Tak tahu creative mana bawa duit |
| 3 | **Tiada tag sumber iklan di chatbot.** Lead dari iklan WhatsApp tak dibezakan dari organik | Tak boleh kira kos per customer sebenar |
| 4 | **Bukti sosial lemah.** 5 gambar testimoni sahaja. Starfighter RM800k belum dapat izin dan agak berisiko | Cold audience tak kenal Sir. Bukti ialah pemecah kebekuan |
| 5 | **Creative terlalu sama.** Hampir semua video ialah Sir cakap depan kamera, sudut "angka dan kos" | Meta perlu idea yang benar-benar berbeza untuk padankan dengan orang berbeza |
| 6 | **Log kempen berhenti 15 Nov.** `case-study/03-result-harian.md` kosong lepas hari 1, kempen Dis tiada rekod | Susah belajar dari apa yang dah diuji |
| 7 | **Retarget mati.** Pelawat dan penonton video tak diikuti | Biasanya di sinilah jualan murah datang |
| 8 | **Tiada peraturan kill/scale bertulis untuk bajet kecil** | Mudah buang iklan terlalu awal atau pegang terlalu lama |

---

## 4. Kajian asas: ads 2026 (ringkas)

Sumber kebanyakan blog agensi dan vendor. Saya tak jumpa halaman rasmi Meta yang sahkan angka. Guna sebagai arah, bukan hukum.

**Creative sekarang jadi targeting.** Sistem pemadanan Meta (Andromeda) menghantar iklan kepada orang berdasarkan apa dalam iklan itu sendiri. Sumber-sumber sepakat: yang penting ialah **kepelbagaian sebenar**, iaitu masalah, persona, emosi dan format berbeza, bukan 10 versi iklan yang sama dengan warna lain. ([Jon Loomer](https://www.jonloomer.com/meta-andromeda-creative-diversification/), [Triple Whale](https://www.triplewhale.com/blog/creative-targeting-ai-driven-delivery.md), [Motion](https://motionapp.com/library/talk/the-new-meta-ads-testing-strategy-10-ads-vs-100-ads/))

Tentang "80% dari creative": saya tak jumpa sumber rasmi untuk angka tepat 80%. Tapi arah Sir betul, dan lebih betul lagi sekarang sebab creative dah jadi cara Meta cari audience.

**Asingkan dua jenis ujian.** Ujian konsep (angle ni ada orang peduli ke?) dan ujian variasi (hook mana paling baik untuk angle yang dah menang). Banyak sumber syorkan ABO untuk test dan CBO untuk scale, sebab CBO cepat tolak bajet ke pendahulu awal. ([Segwise](https://segwise.ai/blog/scaling-meta-ads-2026-guide.md), [Billo H1 2026](https://billo.app/blog/h1-2026-video-ad-benchmarks/))

**Rujukan kasar metrik video (vendor):**

| Metrik | Rumus | Sasaran kasar |
|---|---|---|
| Hook rate | tontonan 3 saat ÷ impression | 25% okay, 30% baik, 40%+ cemerlang |
| Hold rate | thruplay ÷ tontonan 3 saat (definisi berbeza ikut sumber) | ~15%+ |
| Kill awal | belanja 0.5x CPA sasaran | hook rate bawah 20% buang |

Hook rate tinggi tak jamin jualan (Billo jumpa kategori hook tertinggi ROAS rendah). Nilai akhir tetap kos per Purchase.

**Format.** Utamakan 9:16 asli, jangan crop dari mendatar. Jauhkan teks dan logo dari 35% bawah skrin 9:16 (arahan developer Meta). Untuk video, mula dengan teks skrin yang boleh difahami tanpa bunyi. ([Meta developers: Reels ads](https://developers.facebook.com/documentation/ads-commerce/marketing-api/creative/reels-ads))

**Polisi (penting untuk niche kita).** Polisi Meta tentang Unrealistic Outcomes: iklan dengan hasil tertentu (contoh "RM800,000") perlu ayat kelayakan, dan tuntutan kaya cepat atau kerja sikit untung banyak ditolak. Polisi ni dikenakan pada seluruh iklan, termasuk teks atas gambar dan landing page. Disclaimer "bukan jaminan pendapatan" yang kita guna sekarang bagus, tapi **jangan bergantung pada disclaimer sahaja**. ([Meta: Unrealistic Outcomes](https://transparency.meta.com/policies/ad-standards/deceptive-content/unrealistic-outcomes), [Meta: Unacceptable Business Practices](https://transparency.meta.com/policies/ad-standards/fraud-scams/unacceptable-business-practices/))

**CAPI.** Beberapa sumber syorkan Event Match Quality 6 ke atas dan hantar event server-side. Angka peningkatan (13% dan 19%) datang dari satu blog, jangan percaya angka tu. Semak sendiri dalam Events Manager.

---

## 5. Cadangan: apa nak buat (turutan)

### Fasa 0: baiki asas (1 hingga 3 hari, sebelum tambah bajet)

1. **Putuskan offer utama untuk iklan.** Toolkit RM67 sebagai pilihan utama di sales page, Ebook RM37 jadi pilihan kedua. Selari dengan chatbot. (Keputusan Sir.)
2. **Tracking:** buka Events Manager, semak Event Match Quality dan sama ada Purchase datang dari BCL server-side. Tambah UTM pada setiap iklan (`utm_campaign`, `utm_content` = kod creative). Minta WaKlaud tag lead "dari iklan" bila lead hantar mesej auto Meta.
3. **Kutip bukti:** minta 5 hingga 10 pembeli dalam Group WhatsApp Pembeli bagi screenshot atau voice note ringkas (dengan izin). 34 orang dah beli, ini bahan paling murah dan paling kuat.
4. **Update log.** Isi `03-result-harian.md` dan changelog untuk kempen 14 Nov hingga 15 Dis dari data Meta. Saya boleh buat.

### Fasa 1: sprint creative (2 minggu)

Satu kempen ujian, bajet rendah, 5 konsep berbeza, setiap konsep 2 hingga 3 hook. Setiap konsep mesti menyasarkan **orang berbeza atau masalah berbeza**.

| # | Konsep | Sasaran | Format | Bukti dalam data kita |
|---|---|---|---|---|
| 1 | **Kira kos** ("Kos enquiry RM10, kos customer RM333?") | Owner SME yang bayar iklan | Video Sir, 15 hingga 25 saat | Hook angka klik paling murah sekarang |
| 2 | **Skrin chat WhatsApp** (prospek bluetick, ayat team vs ayat yang betul) | Sales / staf yang closing | Rakaman skrin, tiada muka | Belum diuji. Format asli, mudah buat |
| 3 | **Carousel Value Owner Servis** (ulang dan variasi) | Owner servis | Carousel 5 slaid | Kos Purchase paling murah (RM28.29) |
| 4 | **Testimoni pembeli** (screenshot, voice note) | Sesiapa yang ragu | Statik dan video pendek | Belum ada, kutip di Fasa 0 |
| 5 | **Ejen / hartanah** (ulang angle H1, tapi dengan 3 pakej Toolkit) | Ejen hartanah | Video Sir atau poster | Ada sejarah dalam akaun |
| 6 (pilihan) | **Demo ringkas** chatbot dan jadual follow up dalam Toolkit | Orang yang dah tahu masalah | Rakaman skrin | Sokong offer Toolkit |

Peraturan hook: 3 saat pertama kena jelas tanpa bunyi. Hook mesti spesifik kepada pelihat (contoh "Lead RM10 masuk, closing 1 daripada 30?"), bukan "Stop scroll". Sir sudah kenal pasti ayat jenis ni berjaya.

### Fasa 2: struktur dan peraturan (bajet kecil)

| Perkara | Cadangan |
|---|---|
| Kempen ujian | Objektif Sales, Purchase. ABO, setiap konsep satu ad set, bajet sama |
| Bajet ujian | Cukup untuk ~3x harga jualan setiap konsep sebelum nilai. Untuk Toolkit RM67, kira-kira RM25 hingga RM30 setiap konsep |
| Retarget | Hidupkan semula: pelawat 30 hari + penonton video 50% + yang klik WhatsApp. Bajet RM5 hingga RM10 sehari |
| Kill (iklan) | Belanja ~RM20 dan hook rate bawah 20%, atau belanja 1x harga jualan tanpa InitiateCheckout |
| Scale | Konsep dapat 2 Purchase pada CPA bawah ~RM35: gandakan 20% setiap 3 hari, atau pindah ke satu kempen scale |
| Semakan | Setiap 3 hari, bukan setiap hari |
| Frequency | Bawah 2.5 seminggu (kekal dari sasaran sedia ada) |

Break-even CPA untuk Toolkit RM67 ialah ~RM66 (selepas RM1 fee). Sasaran sihat bawah RM35. Untuk Ebook RM37, break-even RM36, tak banyak ruang.

### Soalan untuk Sir (saya perlukan sebelum bina apa-apa)

1. Offer iklan: Toolkit RM67 sebagai utama atau kekal Ebook RM37?
2. Bajet bulan ni: berapa sehari untuk ujian creative?
3. Siapa nak muncul dalam video: Sir sahaja, atau ada pembeli / team boleh rakam?
4. Hakim Yusoff dan pesaing RM48: nak ikut harga atau kekal RM67 dengan nilai lebih?
5. Untuk konsep 4 (testimoni): saya boleh draf mesej minta testimoni kepada Group WhatsApp Pembeli. Nak?

---

## Sumber

- [Jon Loomer: Meta Andromeda creative diversification](https://www.jonloomer.com/meta-andromeda-creative-diversification/)
- [Triple Whale: Your Creative is Now Your Targeting](https://www.triplewhale.com/blog/creative-targeting-ai-driven-delivery.md)
- [Motion: The new Meta ads testing strategy](https://motionapp.com/library/talk/the-new-meta-ads-testing-strategy-10-ads-vs-100-ads/)
- [Segwise: Scaling Meta Ads in 2026](https://segwise.ai/blog/scaling-meta-ads-2026-guide.md)
- [Billo: H1 2026 video ad benchmarks](https://billo.app/blog/h1-2026-video-ad-benchmarks/)
- [Meta developers: Reels ads](https://developers.facebook.com/documentation/ads-commerce/marketing-api/creative/reels-ads)
- [Meta: Unrealistic Outcomes](https://transparency.meta.com/policies/ad-standards/deceptive-content/unrealistic-outcomes)
- [Meta: Unacceptable Business Practices](https://transparency.meta.com/policies/ad-standards/fraud-scams/unacceptable-business-practices/)
