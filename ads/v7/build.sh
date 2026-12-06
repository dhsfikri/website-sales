#!/usr/bin/env bash
# V7: potongan keras + zoom. 4 babak pertama "punch-in" (zoom laju 1.18→1.0), babak lain zoom perlahan 1.0→1.06.
set -e; cd "$(dirname "$0")"; mkdir -p out tmp
while read -r K rest; do
  D=($rest); n=${#D[@]}
  for F in 916 45; do
    : > tmp/list.txt
    for ((i=1;i<=n;i++)); do
      d=${D[$((i-1))]}; fr=$(python3 -c "print(int(round($d*30)))")
      if [ $i -le 4 ]; then z="max(1.18-0.18*on/$fr,1.0)"; else z="min(1.0+0.06*on/$fr,1.06)"; fi
      crop=""; [ "$F" = 45 ] && crop=",crop=1080:1350:0:285"
      ffmpeg -nostdin -v error -y -loop 1 -framerate 30 -t "$d" -i png/$K-s$i.png \
        -vf "scale=2160:3840,zoompan=z='$z':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30$crop,setsar=1,format=yuv420p" \
        -frames:v $fr -c:v libx264 -preset veryfast -crf 18 tmp/$K-$F-$i.mp4
      echo "file '$K-$F-$i.mp4'" >> tmp/list.txt
    done
    ffmpeg -nostdin -v error -y -f concat -safe 0 -i tmp/list.txt -f lavfi -i anullsrc=r=44100:cl=stereo \
      -map 0:v -map 1:a -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a aac -shortest -movflags +faststart out/V7-$K-$F.mp4
    echo "out/V7-$K-$F.mp4"
  done
done < html/durations.txt
rm -rf tmp
