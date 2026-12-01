#!/usr/bin/env bash
# Bina video iklan bukti (B, C, EBOOK) dari video asal + kad penutup.
# Guna: bash build.sh <folder video asal yang ada B.mp4 C.mp4 E.mp4>
set -euo pipefail
SRC=$1; cd "$(dirname "$0")"; mkdir -p out tmp
V="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,fps=30,format=yuv420p"
seg(){ # in start end out
  ffmpeg -v error -y -ss $2 -to $3 -i "$1" -vf "$V" -af "aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.04,areverse,afade=t=in:d=0.06,areverse" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 160k "$4"; }
card(){ # png out seconds
  ffmpeg -v error -y -loop 1 -t $3 -i "$1" -f lavfi -t $3 -i anullsrc=r=48000:cl=stereo -vf "scale=1080:1920,setsar=1,fps=30,format=yuv420p,fade=t=in:d=0.25" -c:v libx264 -crf 18 -c:a aac -b:a 160k -shortest "$2"; }
join(){ # out parts...
  out=$1; shift; : > tmp/list.txt; for p in "$@"; do echo "file '$PWD/$p'" >> tmp/list.txt; done
  ffmpeg -v error -y -f concat -safe 0 -i tmp/list.txt -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:v libx264 -crf 24 -preset slow -c:a aac -b:a 160k -movflags +faststart "$out"; }
hook(){ # in key out cardlen : tajuk skrin penuh 0-1.2s, kemudian bar tajuk di atas sehingga kad penutup
  local d; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); local be; be=$(python3 -c "print(round($d-$4,2))")
  ffmpeg -v error -y -i "$1" -loop 1 -t 1.4 -i hook-$2.png -loop 1 -i bar-$2.png -filter_complex "[1:v]format=rgba,fade=t=out:st=1.15:d=0.25:alpha=1[h];[2:v]format=rgba,trim=0:$be,fade=t=in:st=1.15:d=0.25:alpha=1,fade=t=out:st=$(python3 -c "print(round($be-0.3,2))"):d=0.3:alpha=1[b];[0:v][h]overlay=0:0:eof_action=pass[v1];[v1][b]overlay=0:0:eof_action=pass:shortest=0,format=yuv420p[v]" -map "[v]" -map 0:a -c:v libx264 -crf 24 -preset slow -c:a copy -movflags +faststart "$3"; }
card endcard-B-916.png tmp/cardB.mp4 3; card endcard-C-916.png tmp/cardC.mp4 3; card endcard-E-916.png tmp/cardE.mp4 3.5; card endcard-A-916.png tmp/cardA.mp4 3
# B · Follow Up Sampai Beli: buang "jangan lupa komen", like/share, color bars
seg $SRC/B.mp4 0 23.55 tmp/B1.mp4
join tmp/B.mp4 tmp/B1.mp4 tmp/cardB.mp4; hook tmp/B.mp4 B out/B-follow-up-sampai-beli_916.mp4 3
# C · Ubah Cara Bagi Harga: buang color bars + kad "Seribu Sehari", tamat sebelum "Follow SEKARANG"
seg $SRC/C.mp4 0 6.35 tmp/C1.mp4; seg $SRC/C.mp4 8.1 38.09 tmp/C2.mp4
join tmp/C.mp4 tmp/C1.mp4 tmp/C2.mp4 tmp/cardC.mp4; hook tmp/C.mp4 C out/C-ubah-cara-bagi-harga_916.mp4 3
# EBOOK · Testimoni Bluetick: susun semula, buang sebutan 1.0 / 2.0
seg $SRC/E.mp4 0 4.6 tmp/E1.mp4; seg $SRC/E.mp4 68.5 78.7 tmp/E2.mp4; seg $SRC/E.mp4 47.5 62.2 tmp/E3.mp4; seg $SRC/E.mp4 78.75 93.0 tmp/E4.mp4
join tmp/E.mp4 tmp/E1.mp4 tmp/E2.mp4 tmp/E3.mp4 tmp/E4.mp4 tmp/cardE.mp4; hook tmp/E.mp4 E out/E-testimoni-bluetick_916.mp4 3.5
# A · Testimoni The Sanggul: intro + bercerita (instead of selling) + urgency closing; tamat sebelum sebut vendor lain
seg $SRC/A.mp4 0 6.05 tmp/A1.mp4; seg $SRC/A.mp4 36.85 50.95 tmp/A2.mp4; seg $SRC/A.mp4 62.0 75.05 tmp/A3.mp4
join tmp/A.mp4 tmp/A1.mp4 tmp/A2.mp4 tmp/A3.mp4 tmp/cardA.mp4; hook tmp/A.mp4 A out/A-testimoni-sanggul_916.mp4 3
# E2 · Bluetick versi pendek (Reels): pain bluetick -> terus transfer
seg $SRC/E.mp4 68.5 86.95 tmp/E21.mp4
join tmp/E2.mp4 tmp/E21.mp4 tmp/cardE.mp4; hook tmp/E2.mp4 E2 out/E2-bluetick-pendek_916.mp4 3.5
# Versi 4:5 (feed): crop tengah video + kad 4:5
for k in ${ONLY:-B C E A E2}; do
  f=$(ls out/${k}-*_916.mp4); base=${f%_916.mp4}; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
  case $k in E|E2) cl=3.5;; *) cl=3;; esac
  ck=${k%2}
  body=$(python3 -c "print(round($d-$cl,3))")
  ffmpeg -v error -y -i "$f" -loop 1 -t $cl -i endcard-${ck}-45.png -filter_complex "[0:v]trim=0:$body,setpts=PTS-STARTPTS,crop=1080:1350:0:285[a];[1:v]scale=1080:1350,setsar=1,fps=30,format=yuv420p,fade=t=in:d=0.25[b];[a][b]concat=n=2:v=1:a=0[v]" -map "[v]" -map 0:a -c:v libx264 -crf 24 -preset slow -c:a copy -movflags +faststart -shortest ${base}_45.mp4
done
# Thumbnail JPG (frame pertama dengan tajuk hook)
for f in out/*_916.mp4 out/*_45.mp4; do ffmpeg -v error -y -ss 0.1 -i "$f" -frames:v 1 -q:v 2 "out/thumb-$(basename "${f%.mp4}").jpg"; done
rm -rf tmp
