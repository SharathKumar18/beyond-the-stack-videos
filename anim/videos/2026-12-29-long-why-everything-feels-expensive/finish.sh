set -e; cd /root/work/lf29
python3 join.py && python3 sfx.py
T=$(python3 -c "import json;print(json.load(open('voice/lines.json'))['total'])"); H=$(python3 -c "print(round($T/2,2))")
python3 render_part.py 0 $H part1.mp4 > r1.log 2>&1 & P1=$!
python3 render_part.py $H 9999 part2.mp4 > r2.log 2>&1 & P2=$!
python3 - <<'PY'
import sys; sys.path.insert(0,'.'); from join import ff,level
ff('-i','voice/narration.wav','-i','voice/sfx.wav','-filter_complex','[0][1]amix=inputs=2:duration=first:normalize=0','-ar','48000','-ac','2','mix_raw.wav')
print('final LUFS',level('mix_raw.wav','mix.wav'))
PY
wait $P1; wait $P2; printf "file part1.mp4\nfile part2.mp4\n" > parts.txt
ffmpeg -v error -y -f concat -safe 0 -i parts.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -profile:a aac_low -b:a 256k -ar 48000 -ac 2 -movflags +faststart -shortest final.mp4
ls -la final.mp4; echo FINISHED
