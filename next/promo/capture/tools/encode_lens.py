#!/usr/bin/env python3
"""Turn the changed-frame recording into one constant-rate lens video, green on black with a soft bloom.
encode_lens.py <out_dir> <target.mp4> [end_seconds]"""
import json, subprocess, sys
from pathlib import Path
out = Path(sys.argv[1]).resolve(); target = Path(sys.argv[2]).resolve()
data = json.load(open(out / 'timeline.json'))
if len(sys.argv) > 3:
    data['end'] = float(sys.argv[3])
frames = [e for e in data['timeline'] if 'frame' in e and e['t'] < data['end']]
lines = []
# Hold the first frame from t=0 so video time equals recording time.
first = frames[0]
lines.append(f"file '{out / 'frames' / first['frame']}'\nduration {first['t']:.3f}")
for i, f in enumerate(frames):
    end = frames[i + 1]['t'] if i + 1 < len(frames) else data['end']
    lines.append(f"file '{out / 'frames' / f['frame']}'\nduration {max(end - f['t'], 0.001):.3f}")
lines.append(f"file '{out / 'frames' / frames[-1]['frame']}'")
concat = out / 'concat.txt'
concat.write_text('\n'.join(lines) + '\n')
graph = ("color=c=black:s=576x288:r=30[bk];[bk][0:v]overlay=format=auto:shortest=1,"
         "scale=1728:864:flags=neighbor,format=gbrp,split=3[base][g1][g2];"
         "[g1]gblur=sigma=18[b1];[g2]gblur=sigma=4[b2];"
         "[base][b2]blend=all_mode=screen:all_opacity=0.55[s1];[s1][b1]blend=all_mode=screen:all_opacity=0.7,format=yuv420p")
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', str(concat), '-r', '30',
                '-filter_complex', graph, '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-g', '15',
                '-movflags', '+faststart', '-an', str(target)], check=True)
print(target)
