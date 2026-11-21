#!/usr/bin/env python3
"""RMS in dBFS per window: rms.py <audio> [window_s]. Mono mix, 16 kHz."""
import array, math, subprocess, sys
win = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout
a = array.array('h'); a.frombytes(raw)
n = int(16000 * win)
out = []
for i in range(0, len(a), n):
    chunk = a[i:i + n]
    if not chunk: break
    rms = math.sqrt(sum(x * x for x in chunk) / len(chunk)) / 32768
    out.append(f"{i / 16000:.1f}:{20 * math.log10(rms) if rms > 0 else -99:.0f}")
print(' '.join(out))
