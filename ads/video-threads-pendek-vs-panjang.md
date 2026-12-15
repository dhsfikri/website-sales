# Video animasi: Post Pendek vs Post Panjang (Threads) - arahan Gemini

Data: median akaun @dharmasyamim, post single pendek 9,902 views vs thread panjang 546 views (~18x). Angka median.
Cara: Gemini Canvas buat animasi HTML (teks tepat, tiada huruf rosak). Rakam skrin / eksport jadi MP4 9:16.
Hook: "Tulis KURANG. Views naik 18 kali."

Prompt penuh: lihat mesej sesi 15 Dis (disalin di bawah).

## Prompt Gemini (Canvas)
Build a single self-contained HTML file (HTML + CSS + vanilla JS, no external libraries except Google Fonts "Plus Jakarta Sans") that plays a 24-second animated motion-graphics video in a vertical 1080x1920 frame (scale to fit the browser window, keep 9:16, centered, black letterbox outside).
Style: flat 2D motion graphics, clean and premium. Colors: cream background #faf8f6, pink #e86ca0, deep pink #c93a7a, near-black #14110f, grey #5c534c. Font: Plus Jakarta Sans, weights 600-800. Smooth easing (cubic-bezier(.22,1,.36,1)), bouncy pops for numbers. All text must be exactly as written below, in Malay. Do not add any other words.
Add a "Main semula" button below the frame (outside the video area) to replay. Autoplay on load.

TIMELINE
Scene 1, HOOK (0.0-3.0s): Cream background. Huge bold text slams in word by word, centered: "Tulis" / "KURANG." (KURANG in pink, larger, slight shake on landing) / then "Views naik 18 kali." appears below with the number "18" scaling up big in deep pink. A quick pink flash ring behind "18".
Scene 2, PROBLEM (3.0-8.0s): A simple flat phone outline (near-black, rounded corners) slides up to center. Inside the phone, an endless stack of grey text-line bars scrolls upward fast, feels tiring. Small eye icon with a view counter at the bottom of the phone counts up slowly and stops at "546". Caption above phone: "Thread panjang saya". Caption below: "purata 546 views" (546 in grey). The phone gets a slight sad wobble.
Scene 3, TURN (8.0-12.0s): A pink eraser/swipe sweeps across the phone and the grey bars disappear, leaving only 3 short bars and one bar ending with a pink "?" bubble. Caption: "Saya buang semua." then changes to "Tinggal 3 baris + 1 soalan."
Scene 4, RESULT (12.0-17.0s): A pink "Post" button inside the phone is tapped (ripple). Pink hearts and white reply bubbles burst out and float upward. The view counter races from 0 to "9,902" with a bouncy pop, in deep pink. Caption below: "Post pendek: purata 9,902 views".
Scene 5, COMPARE (17.0-20.5s): Two bars side by side grow from the bottom: a short grey bar labelled "Panjang 546" and a very tall pink bar labelled "Pendek 9,902". Above them: "18x" in big deep pink.
Scene 6, END CARD (20.5-24.0s): Background turns near-black #14110f. White text: "Cara tulis post Threads macam ni" then pink text: "ada dalam ebook saya". Below, a pill badge in pink with black text: "Sale Pertama dari Threads". Bottom small grey text: "Link di bio · @dharmasyamim". Gentle pulse on the pill.
Keep every text inside a safe area (80px side margins, 200px top and bottom) so Threads/Reels buttons do not cover it. Make all animations run from a single timeline so replay is exact.
