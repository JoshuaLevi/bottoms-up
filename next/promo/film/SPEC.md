# SPEC: Next promo

GOAL:    a developer in the workshop room understands in one viewing why Next bundles the gym into one G2 plug-in, and has seen it work.
OUTPUT:  HyperFrames, 1920 x 1080, 30 fps, H.264, silent.
TIME:    44.0 s x 30 = 1320 frames. No music, so cuts follow the lens actions (taps, swipes, screen changes).
LOOK:    two worlds, one palette.
         Lens world: ground #000000; the real simulator capture, 576 x 288 upscaled 3x nearest neighbour with a baked bloom
         (gblur 4 px at 0.55 screen + 18 px at 0.7 screen, done in ffmpeg), shown at 2.7x (1555 x 778) at x 182, y 70.
         Captions under the lens: Inter 500, 42 px, #F2F5F0, a 6 x 48 px lens-green bar at x 198, y 902.
         Green world: ground #25E862 (lens green toned down), ink #04140A. Display Inter 700 at 120 px (-2.5% tracking),
         lines Inter 600 at 56 px. The plug-in slot: #000 box, 1100 x 280, radius 28, lens-green Inter 600 at 150 px.
         Accent: lens green only; in the green world the accent is black (the slot).
OBJECTS: the lens (real capture only), the plug-in slot (a black box that is the G2 display), the Next icon (assets/next-icon.png,
         24 x 24 pixel art from the app, rebuilt as 10 px blocks, never redrawn).
MOTION:  arrivals expo.out 0.3-0.45 s; floods and zooms power2.inOut 0.55-0.6 s / power3.in 0.55 s; exits 0.15-0.2 s blur-out.
         Caption words: blur 6 -> 0 px, 0.13 s, 0.067 s apart. Slot: a closed app collapses CRT-style (scaleY to 0.04 in 0.12 s,
         then scaleX to 0 in 0.1 s); the next one types in at 0.035 s a letter.
SHOTS:   0.0-5.8   hook, lens: set 1 screen, tap at 3.07, check + rest; rest bar floods to green (5.2-5.8).
         5.8-15.0  tension + reveal, green: "Even G2 runs one plug-in at a time"; slot closes Timer, Workout log, Music,
                   Body stats; "Every switch closes the last one"; slot lands on Next; "The whole gym in one plug-in";
                   "What now, and for how long."; zoom through the slot into the lens (14.4-15.0).
         15.0-29.5 proof, lens: swipe fix (7 reps), rest counts down (4x, labelled), set 2 appears at 0:00, tap-then-hold menu,
                   body stats with "demo data".
         29.5-36.35 payoff, lens: pack list, then 0.9 s cuts of backflush, pallet check, V60, intervals, pomodoro;
                   caption bar floods to green.
         36.35-44.0 claim + end card, green: "The phone stays in the locker." then icon + Next + tagline + status line, held 3 s.
BANNED:  glow beyond the lens' own light; particles; purple/blue gradients; glass cards; cream paper + serif; mono caps labels;
         corner brackets and HUD decoration; three cards in a row; logo in a corner; every element fading and sliding up;
         titles moving after they land; any claim beyond: private beta on Even Hub, verified in the simulator; Even Realities logo.
QA:      1.0 (hook lens + caption), 4.0 (check mark), 5.5 (flood mid), 8.0 (slot word + both lines), 11.5 (Next in slot),
         15.5 (swipe wheel), 20.5 (set 2/3), 23.5 (menu), 27.5 (body chart + demo data), 33.0 (montage), 38.0 (claim), 42.5 (end card).
