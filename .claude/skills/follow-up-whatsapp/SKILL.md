---
name: follow-up-whatsapp
description: Tulis ayat follow-up WhatsApp untuk prospek Sir Dharma (ebook closing WhatsApp) ikut struktur dan gaya yang Sir dah sahkan. Guna bila Sir minta ayat follow-up, mesej susulan, template follow-up, atau mesej untuk prospek yang senyap.
---

# Follow-up WhatsApp ala Sir Dharma

## Kemas kini 6 Dis 2026: follow up automatik chatbot

Untuk rule follow up dalam chatbot WaKlaud (FU1-FU3), Sir pilih format lebih pendek: maksimum 40 perkataan, 3 perenggan, satu teknik closing + CTA statement "Boleh kan saya hantar link sekarang." Gambar poster dari `poster-followup/`. Teknik tanya harga (Sir): tanya keperluan dulu, bagi harga, lepas tu letak reward dan dateline. Lihat skill `chatbot-waklaud`.

Disahkan oleh Sir Dharma pada 2 Dis 2026. Ikut semua peraturan di bawah. Jangan kembali ke gaya lama.

## Struktur wajib (5 bahagian, ikut turutan)

1. **Headline sebagai hook**: satu baris, bold guna satu bintang (`*teks*`). Kena pada rasa takut atau pain prospek, bukan statistik kosong.
2. **Simple sharing sebagai value**: satu fakta atau insight yang berguna walaupun prospek tak beli.
3. **Sentuh pain**: apa yang jadi kalau masalah ni dibiarkan.
4. **Offer solution**: sebut isi pakej yang selesaikan pain tu (nama framework atau ebook yang tepat). Jangan sebut harga.
5. **CTA general**: ajak reply kalau solution tu boleh bantu. Tak perlu kata kunci khas.
   - CTA pilihan Sir: `Kalau jadual ni boleh bantu, reply je ya.` (tukar "jadual ni" ikut solution).

## Kesilapan yang Sir tegur (JANGAN ulang)

- Satu blok panjang tanpa perenggan. Setiap bahagian perenggan sendiri, 1 baris kosong di antara.
- Tiada value. Follow-up yang cuma tanya "jadi ke nak ambil?".
- Bagi banyak versi ayat tapi semua hard sell. Lebih baik satu ayat yang betul daripada lima ayat yang sama niat.
- Ayat generik daripada "ebook/teori". Guna fakta dan bahasa Sir sendiri.

## Peraturan bahasa (sama dengan chatbot WaKlaud "Dharma - Closing Ebook")

- DILARANG: "kau", "kamu", "awak", "anda", "korang", "Tuan", "Puan". Tulis tanpa kata ganti.
- DILARANG: "berminat", "minat", "interested".
- Emoji maksimum 1 setiap mesej. Pilihan: ☺️ 🙏 👇
- Bold guna satu bintang `*teks*`.
- BM Malaysia santai: "nak", "ni", "je". Guna ".." untuk nada lembut.
- JANGAN reka testimoni, hasil, case study atau statistik. Fakta hanya dari training data chatbot WaKlaud Sir.

## Semakan akhir

Sebelum beri ayat kepada Sir, semak dengan skill `humanizer` (`.claude/skills/humanizer/SKILL.md`): tiada dash panjang, tiada "bukan X, tapi Y", tiada ayat penutup yang ulang point, tiada ayat chatbot.

## Format output

- Beri ayat dalam **code block** sebagai teks WhatsApp biasa (tiada markdown lain selain `*bold*`), supaya Sir terus copy dan paste.
- Ingatkan: nombor Sir guna WhatsApp Official API (WaKlaud). Prospek yang senyap lebih 24 jam hanya boleh terima **template** yang Meta approve.

## Idea yang Sir suka: follow-up yang jadi bukti

Follow-up tu sendiri ikut framework yang Sir jual. Tambah satu baris supaya prospek perasan, contoh:
`Mesej yang tengah dibaca ni pun salah satu daripadanya ☺️`

## Contoh yang disahkan (Pain 3: team tak konsisten follow up)

```
*Prospek tak reply bukan bermakna tak nak..*

80% jualan berlaku lepas 5 hingga 12 interaksi. Tapi ramai berhenti lepas 1 atau 2 kali je. Takut ganggu, atau tak tahu nak tulis apa selain "macam mana, jadi?"

Akhirnya prospek yang hampir beli, beli dengan orang lain.

Framework Follow Up ada jadual 9x follow up, Hari 1 sampai Hari 35, dengan ayat siap untuk setiap hari.

Mesej yang tengah dibaca ni pun salah satu daripadanya ☺️

Kalau jadual ni boleh bantu, reply je ya.
```

## Fakta yang boleh guna (dari training data chatbot)

- Pain 1, tanya harga lepas tu senyap: harga keluar masa prospek masih "lead". Analogi: "baru nampak kat kenduri, terus ajak akad nikah". Solution: Template Skrip Closing 3.0 (Intro, Fact Finding, Suggestion, baru Bagi Harga; flow bila kena bluetick).
- Pain 2, "mahal" / "nak fikir": rejection cuma 2 punca, belum percaya atau belum cukup duit. Handle sekurang-kurangnya 2 kali sebelum bagi masa. Solution: 10 Framework Handle Rejection (Colored Brain).
- Pain 3, tak konsisten follow up: 80% jualan berlaku selepas 5 hingga 12 interaksi. Solution: Framework Follow Up, jadual 9x (Hari 1, 4, 7, 10, 14, 18, 22, 28, 35).
