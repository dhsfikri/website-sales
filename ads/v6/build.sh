#!/usr/bin/env bash
# Bina video V6 dari png/ : babak (durations.txt) + kad penutup 4s, fade 0.35s
set -e; cd "$(dirname "$0")"; mkdir -p out; X=0.35; END=4.5
while read -r K rest; do
  D=($rest); n=${#D[@]}
  for F in 916 45; do
    in=(); fc=""; i=0
    for d in "${D[@]}" "$END"; do
      i=$((i+1)); if [ $i -le $n ]; then img=png/$K-s$i.png; else img=png/$K-end-$F.png; fi
      dur=$(python3 -c "print($d+$X)")
      in+=(-loop 1 -t "$dur" -i "$img")
      if [ "$F" = 45 ] && [ $i -le $n ]; then fc+="[$((i-1)):v]crop=1080:1350:0:285,setsar=1,fps=30,format=yuv420p[v$((i-1))];"
      else fc+="[$((i-1)):v]scale=1080:-2,setsar=1,fps=30,format=yuv420p[v$((i-1))];"; fi
    done
    tot=$((n+1)); prev="v0"; off=0
    for ((j=1;j<tot;j++)); do
      d=${D[$((j-1))]}; off=$(python3 -c "print(round($off+$d,3))")
      fc+="[$prev][v$j]xfade=transition=fade:duration=$X:offset=$off[x$j];"; prev="x$j"
    done
    total=$(python3 -c "print(round($off+$END+$X,2))")
    ffmpeg -nostdin -v error -y "${in[@]}" -f lavfi -t "$total" -i anullsrc=r=44100:cl=stereo \
      -filter_complex "${fc%;}" -map "[$prev]" -map $tot:a -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -shortest -movflags +faststart out/V6-$K-$F.mp4
    echo "out/V6-$K-$F.mp4 $total s"
  done
done < html/durations.txt
