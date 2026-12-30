---
name: cari-keyword
description: Cari keyword atau topik trending Malaysia yang ada bukti angka untuk video iklan, post Threads dan SEO Sir Dharma. Guna bila Sir minta "cari keyword", "topik viral", "apa trending", "research untuk video", atau nak tukar keyword dalam skrip video.
---

# Cari keyword dan topik trending

Disusun 30 Dis 2026 lepas Sir tegur cara lama: "nampak bijak tapi asal buat".

## Prinsip

1. **Angka dulu, cerita kemudian.** Jangan ambil berita lepas tu panggil trending.
2. **Tunjuk senarai dan angka dulu**, baru cadang pilihan. Sir nak nampak apa yang dijumpai.
3. **Tak ada angka, cakap tak ada.** Jangan teka sebab sesuatu naik ("electricity" bukan bukti orang cerita "bil elektrik").
4. Sir minta 3 keyword dalam satu video, bukan satu.

## Langkah 0: tentukan jenis

| Sir nak | Ukuran | Sumber utama |
|---|---|---|
| **Keyword SEO / ramai orang guna** (default) | Volum bulanan | Keyword Planner + jumlah post Threads |
| **Topik viral sekarang** | Naik dalam 48 jam | Google Trends + Threads media |

Kalau tak jelas, guna volum. Ia tahan lama dan sesuai untuk iklan.

## Langkah 1: kumpul angka (jalankan serentak)

**a. Google Keyword Planner Malaysia (paling boleh percaya untuk volum)**
- `mcp__Zernio__accounts_list` untuk dapatkan ID akaun `googleads`.
- `mcp__Zernio__call_tool`, name `ad_insights_generate_keyword_historical_metrics`, arguments: `account_id`, `countries: ["MY"]`, `keywords: [...]` (20 hingga 30 calon).
- Baca bulan terbaru, bukan purata sahaja. Baca sahaja, jangan sentuh iklan.
- Kosong = tiada data, bukan sifar.

**b. Jumlah post Threads**
`node scripts/threads-tags.js "shopee,gaji,chatgpt"`
- Guna angka "recent". Ia seluruh dunia, bukan Malaysia sahaja.
- Frasa dua perkataan nampak macam dikira longgar (contoh "azam 2027" 67M). Percaya satu perkataan sahaja.

**c. Google Trends Malaysia (48 jam)**
`node scripts/trends.js`
- Bagi 25 teratas sahaja. Halaman seterusnya tak dapat dibaca.
- Halaman "explore" selalu kena 429. Jangan ulang banyak kali.

**d. Threads media Malaysia (untuk topik viral)**
`node scripts/threads-media.js`
- Bagi masa post dan jumlah like/reply. Akaun yang minta login akan dilangkau.

**e. WebSearch**: hanya untuk sahkan KENAPA topik naik, lepas a hingga d.

Tak boleh dibuat: carian keyword dalam Threads (perlu log masuk).

## Langkah 2: tapis

Semua mesti lepas:
1. Ada angka.
2. Pembeli kita (ramai umur 35-54, seller) kenal. Kalau tak ramai tahu, buang terus.
3. Boleh sambung ke jualan dalam satu ayat, tanpa pusing jauh.
4. Selamat untuk iklan: tolak politik, agama, tragedi, orang yang tengah dikecam.

Dah ditolak Sir: ASB/simpanan (tak general), bil elektrik (tiada bukti), kapal Mersing (tak ramai tahu).

## Langkah 3: lapor dan tulis

1. Jadual: keyword, carian Google (bulan), post Threads terkini, seller relate?
2. Pilih 3, dengan sebab sebaris.
3. Skrip lebih kurang 35 saat: hook 3s, tiga keyword (Thread 1 cerita topik, Thread 2 masuk masalah seller), CTA ebook.
4. Hook mesti ikut bukti. Volum: "ramai orang cari". Sebut "tengah viral" hanya kalau ada data 48 jam.
5. Sebut nama jenama atau orang sahaja, jangan guna logo, gambar atau klip.
6. Jangan janji hasil jualan.

## SEO

SEO datang dari post Threads, bukan dari video iklan. Dalam post: keyword dalam ayat pertama dan satu topic tag yang sama. Volum tinggi bermaksud saingan tinggi, jadi jangan janji post naik atas.

## Rujukan 30 Dis 2026 (ambil angka baru setiap kali)

| Keyword | Google MY, Nov 2026 | Threads recent |
|---|---|---|
| ChatGPT | 20.4 juta | 149K |
| Shopee | 1 juta | 652K |
| Gaji | 49,500 | 151K |
| TikTok Shop | 27,100 | 1.6 juta (longgar) |
| IShowSpeed | 22,200 | 40K |
| Khairul Aming | 18,100 | 8.9K |
| Parcel | 9,900 | 18K |
| Bisnes online | 720 | 1 juta (longgar) |

Pilihan akhir: Shopee, gaji, ChatGPT.
