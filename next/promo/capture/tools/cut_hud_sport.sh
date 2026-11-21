#!/bin/sh
# HUD clips for the sport ad v2 (Next at b61978d, real speed): the full lens width.
set -eu
ENC="$(dirname "$0")/../encoded"
DST="$(dirname "$0")/../../sport/assets/hud"
cut() { # name source start end
  ffmpeg -y -v error -ss "$3" -to "$4" -i "$ENC/$2" -vf "fps=30" -an -c:v libx264 -preset medium -crf 18 -g 15 -pix_fmt yuv420p -movflags +faststart "$DST/$1.mp4"
}
cut b02-set lens-v2gym.mp4 16.84 20.64
cut b03-rest lens-v2gym.mp4 20.64 23.64
cut b04-quiet lens-v2gym.mp4 28.7 32.0
cut b05a-golf lens-sgolf.mp4 56.0 58.3
cut b05b-golf lens-sgolf.mp4 58.3 60.6
cut b06-padel lens-v2padel.mp4 4.5 10.8
