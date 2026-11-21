#!/bin/sh
# Cut the HUD clips for the 9:16 ad: left 420 of 576 lens pixels (1260 of 1728 after the 3x upscale).
set -eu
ENC="$(dirname "$0")/../encoded"
DST="$(dirname "$0")/../../ad/assets/hud"
cut() { # name source start end speed
  ffmpeg -y -v error -ss "$3" -to "$4" -i "$ENC/$2" -vf "crop=1260:864:0:0,setpts=PTS/$5,fps=30" -an -c:v libx264 -preset medium -crf 18 -g 15 -pix_fmt yuv420p -movflags +faststart "$DST/$1.mp4"
}
cut a01-packs lens-ad.mp4 2.2 5.2 1
cut a02-set lens-ad.mp4 17.13 21.53 1
cut a03-rest lens-ad.mp4 21.53 24.03 1
cut a03-fix lens-ad.mp4 28.5 31.0 1
cut a04-ff lens-hist.mp4 29.6 39.5 8
cut a04-set2 lens-hist.mp4 39.5 41.8 1
cut a05-step2 lens-v60.mp4 8.6 9.9 1
cut a05-bloomstep lens-v60.mp4 12.6 14.09 1
cut a05-bloom lens-v60.mp4 14.09 17.6 1
