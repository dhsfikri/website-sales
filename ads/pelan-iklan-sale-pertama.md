# Pelan Iklan: Ebook "Sale Pertama dari Threads" (15 Dis 2026)

Ini susulan kepada [kajian-ads-creative-dis2026.md](kajian-ads-creative-dis2026.md) (audit akaun untuk Ebook 2026). Fail ni khas untuk ebook baru. Sumber: `bcl/SERAH-TUGAS-SALE-PERTAMA.md`, sales page `bcl/sales-page-sale-pertama.html`, data Meta dan BCL pada 15 Dis, dan carian polisi Meta.

Status: **cadangan sahaja. Tiada iklan dicipta.** Ikut peraturan Sir: draf dulu, publish bila Sir kata OK, bajet harian bawah RM50.

---

## 1. Apa kita ada

| Aset | Status |
|---|---|
| Produk | Ebook RM13.70, PDF 78 m/s + fail untuk AI (SOUL.md). Janji utama: post Threads tak macam robot AI |
| Sales page | LIVE di BCL form 24416. H1 "Awak baca balik post sendiri. Bunyi macam robot." Ada demo Bab 4, peek bab, FAQ, jaminan refund 7 hari |
| Bukti | 590,869 views dalam 30 hari (akaun Sir sendiri), +215 follower bersih. Jujur tentang had ni dalam page |
| Hasil launch organik 15 Dis | 19 jualan berjaya, RM234.30 (termasuk RM1 caj FPX setiap satu). 15 guna EARLYBIRD (RM10.70), selebihnya RM13.70. 4 jualan pertama dalam 8 minit selepas kongsi |
| Upsell | Halaman terima kasih tawar Ebook 2026 RM67 (form sd-th). Kupon REPEAT47 untuk seorang pembeli |
| Tracking | Pixel 255927347311677 ON, Clarity ON, webhook WaKlaud ON. **CAPI belum** (perlu token Events Manager) |
| Creative siap | Gambar OG `og-sale-pertama-v2.jpg`, mockup 3D hero, 4 gambar muka surat. Video animasi "Tulis KURANG. Views naik 18 kali." baru ada arahan Gemini, belum jadi |
| Audience Meta | Kenalan HP Sir bukan pembeli ~3.7k hingga 4.4k, Group Kelas SD ~1.3k hingga 1.5k, IG Engaged ~1.9k hingga 2.2k, Page Engaged ~1.4k hingga 1.7k. Ada LAL 1% (pembeli, Group Kelas SD, kenalan HP). Audience berasaskan pixel semuanya kecil (~20) |
| Iklan live sekarang | 2 kempen Traffic RM7 sehari setiap satu, masih hala ke Ebook 2026. Tiada satu pun untuk Sale Pertama |

## 2. Matematik: kena fikir macam tripwire

Pembeli bayar caj FPX RM1 sendiri, jadi hasil kita sama dengan harga ebook.

| Harga | Hasil bersih |
|---|---|
| EARLYBIRD (baki ~85 kod) | RM10.70 |
| Harga penuh | RM13.70 |

Data lama untuk Ebook 2026 RM37: kos setiap Purchase RM28 hingga RM49 (audience hangat) dan RM190 (sejuk). Rekod terbaik dalam akaun cuma RM11.92 dan RM14.15, dan setiap satu 1 Purchase sahaja, jadi jangan jadikan ukuran. **Iklan sejuk terus ke RM13.70 hampir pasti rugi.** Handover pun dah tulis begitu.

Jalan keluar ialah upsell. Hasil setiap pembeli depan (harga penuh RM13.70, upsell Ebook 2026 RM67):

| Kadar upsell | Hasil setiap pembeli | Kos Purchase maksimum untuk pulang modal |
|---|---|---|
| 0% | RM13.70 | RM13.70 |
| 5% | RM17.05 | RM17.05 |
| 10% | RM20.40 | RM20.40 |
| 15% | RM23.75 | RM23.75 |

**Kadar upsell sebenar belum diketahui.** Dari 19 pembeli launch, semak berapa orang beli di sd-th. Ini angka paling penting sebelum tetapkan bajet dan sasaran kos.

## 3. Jurang sebelum iklan jalan

| # | Jurang | Tindakan |
|---|---|---|
| 1 | CAPI belum | Sir bagi token Events Manager, lepas tu saya set `enable_facebook_api` di BCL. Tanpa ni Purchase Meta kurang tepat (sebelum ni 9 vs 34) |
| 2 | Tiada audience khas ebook ni | Cipta "Pelawat Sale Pertama 30H" (pixel BCL), "Pembeli Sale Pertama" (untuk exclude), dan LAL 1% pembeli. Pelawat launch hari ni sudah mula mengisi pixel |
| 3 | Kadar upsell tak diketahui | Kira dari BCL (form sd-th selepas 15 Dis) |
| 4 | Cover PDF ada ayat "capai 1M views" dan "terus komen nak beli" | **Jangan guna cover PDF dalam iklan.** Guna mockup 3D yang dah tutup ayat tu. Meta nilai seluruh iklan dan landing page, dan tuntutan hasil tanpa kelayakan boleh ditolak ([polisi Meta](https://transparency.meta.com/policies/ad-standards/deceptive-content/unrealistic-outcomes)) |
| 5 | Hook video "Views naik 18 kali" tak sama dengan H1 page ("bunyi macam robot") | Ujian hook berbeza sambil jaga mesej padan dengan page. Sebut jelas ini data akaun Sir (median), bukan janji kepada pembeli |
| 6 | Link iklan | Guna terus link BCL dengan UTM, jangan klik.vip (pixel klik.vip OFF, dan tracking sumber hilang) |
| 7 | Mesej selepas bayar di WaKlaud belum disemak sebut ebook ni | Semak sebelum trafik masuk |
| 8 | Tiada testimoni pembeli ebook ni | Minta 5 hingga 10 pembeli awal (dengan izin) lepas mereka baca bab 1 hingga 2, lebih kurang 5 hingga 7 hari |

## 4. Cadangan konsep creative (diversiti dulu)

Sasaran: seller baru yang baru explore Threads dan AI, sedar post sendiri bunyi macam robot. Setiap konsep guna masalah atau sudut berbeza, bukan variasi warna. Semua ayat dari isi page sebenar.

| # | Konsep | Hook (cadangan, belum ditapis humanizer) | Format | Bahan |
|---|---|---|---|---|
| 1 | **Ujian robot** | "Baca balik post sendiri. Bunyi macam robot?" | Statik sebelum/selepas, atau rakaman skrin | Demo "Tukar Suara AI" Bab 4 |
| 2 | **Angka jujur** | "590,869 views. Follower naik 215 sahaja." | Kad statistik atau video Sir 15 saat | Data akaun Sir, sudut views bukan jualan |
| 3 | **Pendek lawan panjang** | "Tulis kurang. Views naik 18 kali." (median akaun Sir) | Animasi motion 24 saat | Arahan Gemini dah siap, tinggal hasilkan |
| 4 | **SOUL.md** | "Suruh AI tulis ikut suara awak, bukan suara robot." | Rakaman skrin 9:16 | Fail SOUL.md dalam ebook |
| 5 | **Pelan 14 hari** | "5 minit sehari. Satu produk. 14 hari." | Carousel 5 slaid | Carousel Value ialah format Sales paling murah dalam akaun (RM28.29 setiap Purchase) |
| 6 | **Jaminan** | "Isi sama sebiji dengan ebook lain? Duit awak balik." | Statik pendek | Seksyen jaminan di page |
| 7 (lepas ada) | **Testimoni pembeli** | Petikan sebenar pembeli | Statik atau video pendek | Kutip lepas 7 hari |

Peraturan Sir sedia ada: setiap ad set 3 video + 2 poster, 9:16 dan 4:5 melalui placement customization. Hook video kena boleh difahami tanpa bunyi (tulisan skrin dalam 3 saat pertama).

## 5. Struktur ujian dan peraturan

| Fasa | Audience | Objektif | Bajet cadangan | Tujuan |
|---|---|---|---|---|
| A (hari 1 hingga 7) | Hangat: Kenalan HP bukan pembeli, Group Kelas SD, IG dan Page Engaged | Sales (Purchase) kalau bajet cukup, kalau tak Traffic ke LPV | RM10 hingga RM15 sehari | Ukur CPA dan kadar upsell dengan audience yang dah kenal Sir |
| B (hari 8 hingga 14, jika A lulus) | LAL 1% pembeli + Advantage+ broad | Purchase | Naik 20% setiap 3 hari | Cari audience baru |
| Retarget | Pelawat Sale Pertama 30H, kecuali pembeli | Purchase | RM5 | Menuai pelawat yang tak bayar |

Pool hangat kecil (lebih kurang 8k hingga 9k, dan bertindih), jadi frequency akan cepat naik. Jangan paksa bajet besar.

| Peraturan | Nilai |
|---|---|
| Sasaran kos Purchase | Bawah RM17 (kadar upsell 5%), bawah RM20 jika upsell 10% |
| CTR link | ≥ 1% (sedia ada dalam skill iklan) |
| Klik ke Purchase | IC/LPV > 3% |
| Kill iklan | Belanja ~RM20 dengan 0 InitiateCheckout, atau CTR bawah 0.5% selepas 1,000 impression |
| Jangan ubah | 48 jam pertama kecuali CTR bawah 0.5% |
| Semakan | Setiap 3 hari. Sample kecil, jangan tafsir 1 hingga 2 Purchase |
| Bajet | Semua kempen dalam akaun gabung bawah RM50 sehari. Sekarang ~RM14 sehari jalan untuk Ebook 2026 |

Soalan kenapa iklan RM13.70 dan bukan terus Ebook 2026: pembeli RM13.70 ialah pembeli baru yang boleh di-upsell ke RM67, dan ebook ni dah buktikan organik boleh laku dengan pantas. Tapi bukti organik datang dari rakan dan group Sir. Orang sejuk belum dibuktikan.

## 6. Perkara yang saya tak tahu

- Kadar upsell sebenar dan masa pembeli beli upsell.
- Sama ada pembeli launch kebanyakannya kenalan Sir (kemungkinan besar), jadi CPA sejuk boleh jauh lebih tinggi.
- Sama ada Meta lulus iklan yang sebut "views" dan angka akaun. Disclaimer mungkin tak cukup sahaja, jadi tulis konteks jelas ("pada akaun saya").
- Meta tak benarkan audience retarget terus dari Threads, jadi Threads ialah saluran organik. Iklan bantu dari Facebook dan Instagram. (Belum disemak dalam dokumentasi Meta, sila sahkan.)

## 7. Keputusan yang saya perlukan dari Sir

1. Token CAPI: bila Sir boleh bagi?
2. Mula dengan audience hangat (Fasa A) atau terus uji sejuk?
3. Hasilkan 7 konsep di atas dulu, atau 3 sahaja (1, 3, 4) untuk uji awal?
4. Iklan Traffic Ebook 2026 yang sedang jalan (RM14 sehari): kekal, atau alih bajet ke Sale Pertama?
5. Draf mesej minta testimoni pembeli awal: nak saya tulis?
