# Video Bukti (iklan V4) · 30 Nov 2026

Tiga video bukti dipotong dari video asal Sir (folder Drive "06 Video") untuk ganti iklan yang lemah.

| Output | Asal | Potongan | Tempoh | Guna |
|---|---|---|---|---|
| `B-follow-up-sampai-beli` | ssstik_1742699537870 (29s) | 0–23.55s (buang "jangan lupa komen", like/share, color bars) | 26.6s | Ganti T5 (MIDDLE) |
| `C-ubah-cara-bagi-harga` | SnapSave_1113704779876496 (44s) | 0–6.35s + 8.1–38.09s (buang color bars, kad "Seribu Sehari", "Follow SEKARANG") | 39.5s | Ganti T4 (MIDDLE) |
| `A-testimoni-sanggul` | ssstik_1749959398662 (94s) | 0–6.05 → 36.85–50.95 → 62.0–75.05 (intro, bercerita, urgency; tamat sebelum sebut vendor lain) | 36.4s | MIDDLE · Video viewers |
| `E2-bluetick-pendek` | EBOOK.mp4 | 68.5–86.95 (bluetick → terus transfer) | 22.0s | Retarget / Reels |
| `E-testimoni-bluetick` | EBOOK.mp4 (101s, 464×848) | 0–4.6 → 68.5–78.7 → 47.5–62.2 → 78.75–93.0 (buang sebutan 1.0/2.0) | 47.5s | Retarget |

Setiap video: 9:16 (1080×1920) dan 4:5 (1080×1350, crop tengah), 30fps, −14 LUFS, kad penutup 3 pakej.

- Video output (`out/`) **tidak** disimpan dalam repo (public) kerana memaparkan muka orang lain; izin untuk iklan berbayar belum disahkan.
- Kad penutup: `endcard-{A,B,C,E}-{916,45}.html` → `.png`.
- Bina semula: `bash build.sh <folder dengan B.mp4 C.mp4 E.mp4>`.
