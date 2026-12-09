# Serah tugas: ebook "Sale Pertama dari Threads" (RM13.70)

Dikemas kini 9 Dis 2026. Branch kerja: `claude/upbeat-galileo-7b1frs`.

## Matlamat
Ebook front-end RM13.70 (bawah RM15) untuk biayai iklan Meta. Selepas bayar, halaman terima kasih tawar upsell Ebook 2026 (RM67). Janji utama: "Tulis post Threads yang tak macam robot AI". Tiada janji views/jualan (risiko polisi iklan Meta).

## Keputusan Sir (dah sahkan)
- Pasaran: baru explore Threads (organic), baru explore AI, nak post tak nampak AI. Janji utama = post tak macam robot AI.
- H1 page: "Awak baca balik post sendiri. Bunyi macam robot."
- Page versi pendek, ada seksyen sebelum/selepas (dari Bab 4), jangkaan audiens, modul + kenapa lain, gambar muka surat ebook.
- Pendedahan jujur: Sir guna AI untuk draf, lepas tu semak sendiri.
- Cover akan jadi mockup 3D. Split test dengan creative iklan. Fokus salespage dulu.
- Chatbot baru guna nombor 014 (0147711169); bot lama berhenti hanya semasa tukar, preview dulu.

## Status
- Borang BCL **24416** (slug `sale-pertama-threads`): Custom HTML dipasang, **inactive**. Pixel Meta `255927347311677` ON. Webhook WaKlaud `payment-success` ON. Redirect: `https://dhsfikri.github.io/website-sales/terima-kasih-sale-pertama.html`.
- Protected content `1UP8J3RE` (show_on_receipt = true).
- Fail sumber page: `bcl/sales-page-sale-pertama.html`. Pratonton (gambar dibenam): `bcl/preview-sale-pertama.html`. Gambar: `bcl/sale-pertama-img/`.
- Gambar dalam BCL (media library): mockup, muka surat 8, 29, 42. Muka surat 63 sengaja tidak dimasukkan (Sir belum sahkan gambar orang dalam acara).
- Halaman terima kasih: `terima-kasih-sale-pertama.html` (belum merge ke main, link redirect akan 404 sampai merge).

## Belum siap
1. CAPI Meta: perlu token dari Sir (Events Manager). Lepas tu `update_form_facebook_pixel` dengan `enable_facebook_api: true`.
2. Microsoft Clarity: perlu Project ID. BCL tiada ruang khas, letak skrip dalam HTML page dan halaman terima kasih.
3. Merge branch ke main (perlu kebenaran Sir) supaya halaman terima kasih hidup.
4. Sahkan ZIP protected content (PDF + `ebook-untuk-AI` teks) ada dalam `1UP8J3RE`.
5. Test beli sebenar (resit, webhook WaKlaud, redirect), padam transaksi test, baru aktifkan borang.
6. Cover PDF masih ada "capai 1M views" dan "terus komen nak beli". Mockup di page dah tutup ayat tu. Sir kena edit fail design.
7. WaKlaud: chatbot baru di 014, template Utility, hentikan bot lama masa tukar. Rekod dalam `case-study/`.
8. Iklan: audiens hangat dulu (followers/engaged/pelawat, LAL 1% Kelas SD, umur 25-44), hitung titik pulang modal vs RM13.70 sebelum buka. Data lepas: CPA pembelian RM28 hingga RM49 (hangat), RM190 (sejuk). Split test 2 hook.

## Nota
- Ebook Drive folder `1DsSAdoZgVVolPBlFL6tXQZ0MlYtBDtwJ`; PDF id `1xRRWRDQbWNGuT92wo9CHUnY_aF3VrDx7` (78 muka surat).
- Angka akaun (Insights 9 Nov hingga 8 Dis 2026): 590,869 views, +215 follower bersih, post terbaik 65,747.
- Jangan reka fakta; claim tak dibuktikan masuk `Semak (Sir)`.
