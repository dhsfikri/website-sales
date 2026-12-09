---
name: poster-jualan
description: Buat poster jualan/follow up untuk Sir Dharma (HTML → PNG 1080x1350 dengan cover ebook) untuk dihantar oleh chatbot WaKlaud. Guna bila Sir minta gambar, poster, atau visual untuk pakej, kupon, atau follow up.
---

# Poster jualan Sir Dharma

## Gaya (ikut poster sedia ada)

- Saiz 1080x1350 (4:5), latar hijau gelap `#0B1F17`, aksen hijau `#5BE39B`, kuning `#F5C542`, merah `#E8573F`.
- Font Inter / Inter Display (tajuk 84-104px, weight 900).
- Tag kuning di atas (contoh "OFFER SPECIAL · TEAM SALES BARU", "TIPS CLOSING #1").
- Cover ebook dari `assets/covers/`. **Cover Ebook 2026 (`ebook-2026.jpg`) mesti paling depan.**
- Guna nama "10 Framework Handle Rejection", bukan nama lain.
- Ayat pendek, spesifik, tiada "paling", tiada fokus target.

## Fail

- `poster-pakej/` - toolkit, 3pakej, kupon. Render: `node poster-pakej/shot.js`
- `poster-followup/` - fu1-3 (contoh chat "Selalu buat" vs "Cuba buat"), `base.css`. Render: `node poster-followup/shot.js`

## Langkah

1. Tulis HTML (salin gaya dari poster sedia ada).
2. Render dengan Playwright (sudah terpasang, `require('playwright')`).
3. **Baca PNG dan semak overlap / terlebih ke bawah** sebelum hantar. Betulkan CSS kalau perlu.
4. Commit + push, hantar PNG kepada Sir (SendUserFile).
5. Beri langkah masukkan ke WaKlaud: AI Behaviour/keyword = attach gambar dalam editor (jadi token `{{media:ID}}`); follow up = ruangan "Image or voice note". Lepas Sir masukkan, semak dengan `get_chatbot` / `test_chatbot`.
