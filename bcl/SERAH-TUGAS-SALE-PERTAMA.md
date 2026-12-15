# Serah tugas: Sale Pertama dari Threads (kemas kini 15 Dis 2026, selepas launch)

Fasa seterusnya: **IKLAN META** (sesi baru). Baca fail ini + `.claude/skills/iklan-meta-sirdharma/SKILL.md`.

## Produk
- Ebook "Sale Pertama dari Threads", RM13.70. PDF 78 muka surat + fail untuk AI (.docx).
- PDF sumber: Google Drive fileId `1xRRWRDQbWNGuT92wo9CHUnY_aF3VrDx7` (folder `1DsSAdoZgVVolPBlFL6tXQZ0MlYtBDtwJ`).

## BCL (semua LIVE)
- Form **24416**, slug `sale-pertama-threads`, Active. Custom HTML dari `bcl/sales-page-sale-pertama.html` (tukar `sale-pertama-img/...` ke URL CDN BCL bila pasang; senarai URL di bawah).
- Pixel Meta `255927347311677` ON. CAPI: **belum** (perlu token Events Manager dari Sir).
- Webhook WaKlaud `payment-success` ON (URL dalam BCL, jangan simpan di repo).
- Redirect lepas bayar: `https://dhsfikri.github.io/website-sales/terima-kasih-sale-pertama.html` (live, ada nota 2 fail + WhatsApp 016-767 7759).
- Caj FPX dibayar pembeli (+RM1): harga penuh RM14.70, EARLYBIRD RM11.70.
- Protected content `1UP8J3RE`: 2 fail (PDF + ebook-untuk-ai.docx). PDF dimuat naik semula 15 Dis (sebelum itu pembeli awal hanya nampak .docx). Sir pilih tak hantar mesej susulan.
- Microsoft Clarity `ztbmc1j4bg` dalam salespage (borang bayaran BCL dalam iframe, tak dirakam).
- Gambar CDN BCL: hero `inline-image-nojzU8No-6b19654853564.webp`, p8 `inline-image-Q3x8NeZm-6b19654a526b1.jpg`, p29 `inline-image-zrzsQqxH-6b19654b81878.jpg`, p42 `inline-image-pYliMn8O-6b19654cb4ab7.jpg` (semua di `https://platform-bcl.bsb-cdn.com/media/2026/12/`).

## Salespage (isi utama)
Hero mockup 3D, demo "Tukar Suara AI" (Bab 4), checklist 5 saat, peek Bab 1/4/5 + lightbox, stat 590,869 views / 30 hari, FAQ, **jaminan refund** ("Isi sama sebiji dengan ebook orang lain? Duit awak, kami refund", 7 hari, tiada logo: Sir tolak semua logo/cop), nota 2 fail + WhatsApp di #bayar dan FAQ. Tiada em-dash, tiada "korang".

## Kupon
- `EARLYBIRD` (id 5454): RM3 off, had 100, tiada tamat, form 24416 sahaja.
- `REPEAT47` (id 5457): 47%, 1 guna, tamat 18 Dis, form `sd-th` 22025 (Pakej Semua Ebook RM99 jadi RM52.47). Untuk seorang pembeli Sale Pertama yang nak repeat order.

## Link promo
- Preview ebook (WhatsApp/Threads): `https://dhsfikri.github.io/website-sales/salespertama/` (page OG + redirect terus ke BCL, gambar `bcl/sale-pertama-img/og-sale-pertama-v2.jpg`, susun ikut crop petak WhatsApp).
- Short link: `klik.vip/salespertama` (redirect ke BCL). **Cloaking mesti OFF** (iframe rosakkan bayaran iPhone; BCL hantar X-Frame-Options SAMEORIGIN). Pixel klik.vip elok OFF (PageView berganda). `klik.vip/salespertama-th` lama: jangan guna.
- klik.vip tak boleh set gambar preview tanpa cloaking (OG dalam bahagian Cloaking sahaja).
- Ayat promo: `bcl/ayat-promo-sale-pertama.md`.

## Keputusan launch (15 Dis, organik: group WA + status + Threads, tiada iklan)
- 18 jualan berjaya 14:44 - 17:56 (1 FPX gagal, pembeli sama berjaya kemudian).
- 15 guna EARLYBIRD (RM11.70), 3 harga penuh (RM14.70). Kutipan ~RM219.60. Baki EARLYBIRD ~85.
- Semua jualan dari link organik; 4 jualan pertama dalam 8 minit selepas kongsi.

## Untuk fasa iklan (belum buat apa-apa)
1. CAPI token (Events Manager) sebelum iklan, supaya Purchase dikira tepat.
2. Hitung titik pulang modal: untung bersih ~RM10.70-13.70 sejualan. Data lama CPA RM28-49 (hangat), RM190 (sejuk) untuk Ebook 2026 RM37: iklan sejuk untuk RM13.70 hampir pasti rugi. Mula dengan audiens hangat (engaged IG/FB/Threads, pelawat page, pembeli lama), atau guna ebook ni sebagai tripwire + upsell (Pakej Semua Ebook / REPEAT).
3. Kreatif: video animasi "Tulis KURANG. Views naik 18 kali." (arahan Gemini Canvas: `ads/video-threads-pendek-vs-panjang.md`), gambar `og-sale-pertama-v2.jpg`, mockup hero.
4. Peraturan Sir: draf dulu, publish hanya bila Sir kata "publish"/"OK"; bajet < RM50/hari; 3 video + 2 poster setiap ad set.

## Belum siap / nota
- Cover PDF masih ada ayat "capai 1M views" dan "terus komen nak beli" (Sir kata abaikan).
- WaKlaud: belum disemak sama ada mesej selepas bayar sebut ebook ini.
- Borang senarai (lead form) perlukan add-on Lead Forms BCL; draf di `bcl/draf-senarai-sale-pertama.md`.
- Repo AWAM: jangan simpan nama/nombor/emel pembeli.
