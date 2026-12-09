---
name: chatbot-waklaud
description: Urus chatbot WaKlaud "Dharma - Closing Ebook" Sir Dharma (semak chat prospek, ubah AI Behaviour, keyword rule, follow up, test, rekod dalam repo). Guna bila Sir minta "semak chat", ubah/baiki chatbot, tambah gambar, follow up, atau test bot.
---

# Chatbot WaKlaud · Dharma - Closing Ebook

Disusun 6 Dis 2026 dari kerja bersama Sir Dharma. Ikut semua peraturan ni.

## Fakta tetap

- Chatbot ID: `cmx4u2b0a01cyjop94qevgoym`, nombor Sweet Cactus Sales +60147711169 (014), model claude-haiku-5-5.
- Dashboard: https://www.waklaud.my/chatbots/cmx4u2b0a01cyjop94qevgoym
- Link bayaran semua pakej: https://sweetcactusenterprise.bcl.my/form/sd-wa
- Kod kupon: PREVIEW10 (potong RM10, sah 24 jam, khas yang WhatsApp terus).
- Teks penuh AI Behaviour yang live + keyword rules + follow up: `case-study/chatbot-ai-behaviour.md`.
- Murpati (nombor 016) ialah nombor peribadi Sir. JANGAN baca chat peribadi dia.

## Gambar (media token) - WAJIB kekal bila tulis semula

| Token | Poster | Di mana |
|---|---|---|
| `{{media:cmxb29ocf00h41q37v609wj06}}` | toolkit.png (harga Toolkit) | AI Behaviour, FORMAT HARGA TOOLKIT |
| `{{media:cmxb2e5j500hm1q37ujm5b6yy}}` | kupon.png | AI Behaviour, PAYMENT DENGAN KOD |
| `{{media:cmxb29o7j00h31q37y6g1mh0o}}` | 3pakej.png | Keyword rule "berapa harga" |

Gambar follow up (fu1-3.png) diattach oleh Sir dalam ruangan "Image or voice note"; tool tak nampak gambar ni.

## Strategi jualan (keputusan Sir, 6 Dis 2026)

- Semua prospek ikut flow sama. Fokus jual **Pakej Toolkit RM67** ("harga orang boleh komit").
- RM37 (Pakej Asas) hanya bila prospek tanya murah, atau masih tak mampu lepas kod. Sebab: RM37 cuma teknik closing, tiada follow up dan rejection.
- RM99 (Pakej Semua Ebook, 15 ebook) cuma dimaklumkan dalam mesej payment. Jangan pujuk.
- Flow: intro/welcome → masalah 1/2/3 → bisnes → sangkut dekat mana → iklan okay? → FORMAT HARGA TOOLKIT → mahal → "cuma bajet?" → KOD RM57 → PAYMENT.
- Senarai masalah (sync dengan welcome): 1 bluetick, 2 tak tahu bila closing / tak berani, 3 tak konsisten follow up.

## Gaya bahasa Sir (wajib untuk semua ayat bot, follow up, keyword)

- Maksimum 40 perkataan setiap mesej (kecuali intro). Sebab tambahan: chat seterusnya.
- Perenggan 1 ayat pendek, baris kosong antara perenggan, maksimum 3 perenggan.
- CTA mesti **statement**, bukan soalan: "Boleh kan saya hantar link sekarang."
- BM santai Malaysia ("nak", "ni", "je", ".."). Spesifik pasal isi, jangan kabur.
- DILARANG: "paling" (paling kena/sesuai/dekat), "Bagus", "Baik", kau/kamu/awak/anda/korang/Tuan/Puan, berminat/minat, gimana/aja, dash panjang, "bukan X tapi Y", catatan dalaman.
- Fokus strategi follow up dan teknik closing. JANGAN fokus target atau formula 1-4-6-10.
- Nama yang betul: "10 Framework Handle Rejection", "Ebook 2026", "Jadual 9x follow up".
- Jangan reka isi ebook, testimoni atau statistik. Fakta dari training data sahaja (contoh: 80% jualan lepas 5 hingga 12 interaksi).

## Cara kerja (WAJIB)

1. **Sentiasa mula dari versi live**: `get_chatbot` dulu. Sir selalu edit sendiri dalam dashboard.
2. **Preview dulu, simpan lepas Sir sahkan** ("simpan", "okay simpan"). Tunjuk ayat atau perubahan, akhiri dengan soalan approval yang jelas.
3. Simpan AI Behaviour: `update_chatbot`, field `ai_behaviour`, mode `replace`, `confirm=true`. Edit dalam bahagian yang betul, jangan append. Kekalkan semua `{{media:...}}`.
4. Lepas simpan: `test_chatbot` (maksimum 8 mesej customer; simulator TAK hantar welcome, jadi mesej pertama dapat intro contact lama). Guna `checks` untuk "paling", 40 perkataan, CTA, harga RM67.
5. Rekod dalam repo, commit dan push ke branch session:
   - `case-study/chatbot-ai-behaviour.md` (teks penuh live, tarikh, panjang aksara)
   - `case-study/04-changelog.md` (seksyen tarikh, paling baru di atas)
   - `case-study/learning-log-chatbot.md` (pengajaran + baris test). TANPA nama atau nombor prospek.
6. Prompt AI: elak arahan tanpa syarat (AI anggap keadaan). Guna "SEMAK DULU ... TIADA / ADA". Rule bercanggah buat bot keliru: pastikan simple dan tersusun.

## Had tool WaKlaud

- `add_keyword_rule` dan `add_follow_up_rule` cuma boleh **tambah**. Edit, padam, attach gambar dan butang: Sir buat dalam dashboard (beri langkah).
- Follow up `no_reply`: delay dikira dari mesej terakhir. Free-form hanya dalam 24 jam; lebih dari 1440 min perlu template Meta yang approved.
- Setiap mesej masuk dapat balasan AI sendiri. Kalau bot balas 3 kali: Rate limit di Delivery & Limits (cadangan 1 mesej / 30 saat).
- Keyword rule jalan sebelum AI.
- Soalan "macam mana nak buat dalam WaKlaud": guna `waklaud_guide` dulu. Jangan salahkan server WaKlaud tanpa bukti.
- Broadcast: draf sahaja.

## Semak chat ("semak chat prospek")

1. `daily_report` + `search_conversations` (days=1). Masa dalam search ialah UTC; transcript ialah waktu Malaysia.
2. Baca chat dengan `get_conversation`. Langkau chat Sir sendiri (Dharma Syamim) dan chat yang Sir dah pause.
3. Laporkan: lead perlu tindakan Sir (terutama yang hampir tutup 24 jam), follow up jalan atau tak, silap bot (contoh ayat sebenar), cadangan pembetulan dalam code block.
4. Silap serius (harga/link salah, reka fakta, kata terlarang): betulkan walaupun 1 chat. Isu gaya: tunggu 2 chat.

## Follow up live (6 Dis 2026)

FU1 180 min (tanya keperluan → bagi harga → reward + dateline), FU2 420 min (jangan terus diskaun), FU3 600 min (jangan berhenti follow up). Ayat penuh dalam `case-study/chatbot-ai-behaviour.md`. Poster dalam `poster-followup/`.

## Tugasan Sir yang belum sah (semak bila sesuai)

- Rate limit 1 mesej / 30 saat dah set?
- PREVIEW10 berfungsi untuk Pakej Toolkit dalam BCL?
- Ayat WHY untuk masalah 1 (bluetick) dan 2 (tak berani closing) untuk training data.
- Meta prefilled message, isu sync coexistence (lapor support WaKlaud).
