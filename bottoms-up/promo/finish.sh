#!/bin/sh
# Derives the review sheet, the 16:9 projector cut, the poster and the web copy from a rendered vertical film.
# Usage (from demo/promo):  sh finish.sh        -> from bottoms-up-promo-9x16.mp4 (all outputs)
#                           sh finish.sh -alt   -> from bottoms-up-promo-9x16-alt.mp4 (16:9 and review sheet only, suffixed)
set -e
cd "$(dirname "$0")"
SUF="$1"
SRC="bottoms-up-promo-9x16$SUF.mp4"
mkdir -p review

# One frame per second, 10 columns
ffmpeg -v error -y -i "$SRC" -vf "fps=1,scale=216:-1,tile=10x3" -frames:v 1 "review/contact-sheet$SUF.png"

# 16:9: the upper 1080x1200 of the film (lens, titles, captions) inside the arcade frame, INSERT COIN blinking
ffmpeg -v error -y -loop 1 -framerate 30 -i wide/frame-nocoin.png -loop 1 -framerate 30 -i wide/frame-coin.png -i "$SRC" \
  -filter_complex "[2:v]crop=1080:1200:0:150,scale=900:1000:flags=lanczos[v];[0:v][1:v]overlay=enable='lt(mod(t,0.9),0.55)'[bg];[bg][v]overlay=74:40:shortest=1,format=yuv420p[out]" \
  -map "[out]" -map 2:a -c:v libx264 -preset medium -crf 17 -r 30 -c:a aac -b:a 192k -movflags +faststart "bottoms-up-promo-16x9$SUF.mp4"

if [ -z "$SUF" ]; then
  # Poster: the high-score moment with the lens visible
  ffmpeg -v error -y -ss 16.4 -i "$SRC" -frames:v 1 -q:v 2 bottoms-up-poster.jpg
  # Web copy: 720x1280, capped so it stays under 6 MB
  ffmpeg -v error -y -i "$SRC" -vf "scale=720:1280:flags=lanczos" -c:v libx264 -preset slow -crf 24 -maxrate 1500k -bufsize 3000k -pix_fmt yuv420p \
    -c:a aac -b:a 128k -movflags +faststart bottoms-up-promo-web.mp4
fi

for f in "$SRC" "bottoms-up-promo-16x9$SUF.mp4"; do
  echo "== $f"; ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration,size -of default=nw=1 "$f"
done
