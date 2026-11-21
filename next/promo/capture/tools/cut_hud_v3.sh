#!/bin/sh
# HUD clips for the sport ad v3. The gym rest view's "0 min · ~1 kcal" row (lens y 188-203) is masked:
# it reads oddly at the start of a workout, and kcal is only an estimate.
set -eu
ENC="$(dirname "$0")/../encoded"
DST="$(dirname "$0")/../../sport-v3/assets/hud"
MASK="drawbox=x=0:y=552:w=1320:h=78:color=black:t=fill"
cut() { # name source start end [extra filter]
  vf="fps=30"
  [ $# -ge 5 ] && vf="$5,fps=30"
  ffmpeg -y -v error -ss "$3" -to "$4" -i "$ENC/$2" -vf "$vf" -an -c:v libx264 -preset medium -crf 18 -g 15 -pix_fmt yuv420p -movflags +faststart "$DST/$1.mp4"
}
cut c02-set lens-v2gym.mp4 17.64 20.64
cut c03-rest lens-v2gym.mp4 20.64 23.04 "$MASK"
cut c04-quiet lens-v2gym.mp4 29.6 32.6 "$MASK"
# Golf walk after the approach shot, same session as Ask (capture/out-v3-golf): tap = stroke 2, 144 -> 135 m.
cut c05-golf lens-v3golf.mp4 88.4 91.9 "$MASK"
cut c07-padel lens-v2padel.mp4 4.6 9.6
# Ask beat (capture/out-v3-golf, ?golf=demo&ask=demo, real speed, one session with the walk): corner, menu, Listening and answer, fold to the corner.
# Four segments joined with time cuts, kcal row masked; see sport-v3/ask_timing.json for the caption and audio timing.
T="$(mktemp -d)"
i=0
# Only the full golf page carries the kcal row; the corner and menu segments stay unmasked (the menu has a row there).
for seg in 12.0:12.8:none 13.85:14.85:none 15.95:19.30:mask 25.3:26.45:mask; do
  range="${seg%:*}"; vf="fps=30"; [ "${seg##*:}" = mask ] && vf="$MASK,fps=30"
  ffmpeg -y -v error -ss "${range%%:*}" -to "${range##*:}" -i "$ENC/lens-v3golf.mp4" -vf "$vf" -an -c:v libx264 -crf 16 -g 15 -pix_fmt yuv420p "$T/p$i.mp4"
  echo "file '$T/p$i.mp4'" >> "$T/list.txt"
  i=$((i+1))
done
ffmpeg -y -v error -f concat -safe 0 -i "$T/list.txt" -vf fps=30 -an -c:v libx264 -preset medium -crf 18 -g 15 -pix_fmt yuv420p -movflags +faststart "$DST/c06-ask.mp4"
rm -rf "$T"
# Music beat: three stills from the ?music=demo stand-in (capture/music, made-up track names) held 1.2/1.4/1.4 s.
# The kcal row is masked on the two rest views, not on the menu (its "Play / pause" row sits there).
# The rest timer row (lens y 52-76) is masked too: the stills read 2:25 and 2:17, and the corner beat that follows
# (from the gym session) collapses at 2:22, so a visible timer would run backwards across the cut.
cut c03b-music lens-music.mp4 0 4.0 "drawbox=x=0:y=552:w=1320:h=78:color=black:t=fill:enable='not(between(t,1.2,2.6))',drawbox=x=0:y=150:w=600:h=84:color=black:t=fill:enable='not(between(t,1.2,2.6))'"
