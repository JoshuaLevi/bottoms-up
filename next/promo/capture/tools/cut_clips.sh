#!/bin/sh
# Cut the shot clips for the film from capture/encoded/lens.mp4 (times are recording seconds).
set -eu
SRC="$(dirname "$0")/../encoded/lens.mp4"
DST="$(dirname "$0")/../../film/assets/lens"
cut() { # name start end speed
  ffmpeg -y -v error -ss "$2" -to "$3" -i "$SRC" -vf "setpts=PTS/$4,fps=30" -an -c:v libx264 -preset medium -crf 18 -g 15 -pix_fmt yuv420p -movflags +faststart "$DST/$1.mp4"
}
cut c01-hook 5.0 10.8 1
cut c02-fix 10.9 13.6 1
cut c03-countdown 13.6 23.1 4
cut c04-nextset 23.1 25.6 1
cut c05-menu 29.6 32.8 1
cut c06-body 43.0 46.8 1
cut c07-packs 35.2 41.0 2.5
cut c08-backflush 65.55 66.45 1
cut c09-pallet 78.0 78.9 1
cut c10-v60 91.5 92.4 1
cut c11-intervals 102.5 103.4 1
cut c12-pomodoro 113.5 114.4 1
