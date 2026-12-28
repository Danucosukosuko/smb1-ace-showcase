#!/usr/bin/env bash
# Captura, sonido y composicion del video. Salida: build/smb1-ace-showcase-inputs-ram.mp4
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$HERE/../../build"; cd "$HERE/../../build"
python "$HERE/capture.py"
node "$HERE/apu_synth.js"
python "$HERE/render.py" 1 17500 p1.mp4 27 & A=$!
python "$HERE/render.py" 17500 35000 p2.mp4 27 & B=$!
python "$HERE/render.py" 35000 52581 p3.mp4 27 & C=$!
wait $A && wait $B && wait $C || { echo FALLO; exit 1; }
python - <<'P'
import numpy as np,wave
w=wave.open("son.wav");x=np.frombuffer(w.readframes(10**9),"<i2").astype(float)
r=np.linspace(0,1,240);o=[];a=800
for i in(3345,3451):
    s=x[a:(i+1)*800].copy();s[-240:]*=r[::-1]
    if o:s[:240]*=r
    o+=[s,np.zeros(390*800)];a=(i+1)*800
s=x[a:52581*800].copy();s[:240]*=r;s[-24000:]*=np.linspace(1,0,24000);o.append(s);y=np.concatenate(o).astype("<i2")
v=wave.open("son2.wav","wb");v.setnchannels(1);v.setsampwidth(2);v.setframerate(48000);v.writeframes(y.tobytes());print("audio",len(y)/48000)
P
printf "file p1.mp4\nfile p2.mp4\nfile p3.mp4\n" > lista.txt
ffmpeg -y -v error -f concat -i lista.txt -i son2.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 128k -ac 2 -movflags +faststart smb1-ace-showcase-inputs-ram.mp4
ls -la smb1-ace-showcase-inputs-ram.mp4
