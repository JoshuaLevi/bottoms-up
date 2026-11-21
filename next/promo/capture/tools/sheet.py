#!/usr/bin/env python3
"""Contact sheet of the recorded lens at given times: sheet.py <out_dir> <png> t1 t2 ..."""
import json, subprocess, sys
from pathlib import Path
out = Path(sys.argv[1]); target = sys.argv[2]; times = [float(x) for x in sys.argv[3:]]
frames = [e for e in json.load(open(out / 'timeline.json'))['timeline'] if 'frame' in e]
def at(t):
    shown = [f for f in frames if f['t'] <= t]
    return shown[-1]['frame'] if shown else frames[0]['frame']
args = []; labels = []
for t in times:
    args += ['-i', str(out / 'frames' / at(t))]
cols = 4
rows = (len(times) + cols - 1) // cols
parts = []
for i, t in enumerate(times):
    parts.append(f"[{i}:v]split[a{i}][b{i}];[b{i}]drawbox=c=black:t=fill[g{i}];[g{i}][a{i}]overlay,drawtext=text='{t}':x=500:y=4:fontcolor=white:fontsize=18,pad=580:292:2:2:gray[v{i}]")
# pad missing
n = len(times)
for j in range(n, rows * cols):
    parts.append(f"color=c=gray:s=580x292:d=1[v{j}]")
layout = '|'.join(f"{(k % cols) * 580}_{(k // cols) * 292}" for k in range(rows * cols))
parts.append(''.join(f"[v{k}]" for k in range(rows * cols)) + f"xstack=inputs={rows*cols}:layout={layout}")
subprocess.run(['ffmpeg', '-y', '-v', 'error', *args, '-filter_complex', ';'.join(parts), '-frames:v', '1', target], check=True)
