#!/usr/bin/env bash
# Round presenter bubble (Sharath) bottom-right of a 1920x1080 long-form video, white ring (RING=0xRRGGBB to change), looped to length.
#   bash face/add_face.sh <in.mp4> <out.mp4> [face_loop.mp4]
# Exits 3 (and copies input) if no face clip exists yet.
set -e
IN=$1; OUT=$2; FACE=${3:-$(dirname "$0")/face_loop.mp4}
if [ ! -s "$FACE" ]; then echo "no face clip yet - skipping bubble"; cp "$IN" "$OUT"; exit 3; fi
D=${D:-340}; R=$(python3 -c "print($D/2-0.5)"); RI=$((D/2-8)); RO=$((D/2-1))
ffmpeg -v error -y -i "$IN" -stream_loop -1 -i "$FACE" -filter_complex \
"[1:v]fps=30,scale=$D:$D:force_original_aspect_ratio=increase,crop=$D:$D,format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='255*lte(hypot(X-$R,Y-$R),$RI)'[f];\
color=c=${RING:-0xFFFFFF}:s=${D}x${D}:r=30,format=rgba,geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':a='255*between(hypot(X-$R,Y-$R),$RI,$RO)'[ring];\
[f][ring]overlay=0:0[fr];[0:v][fr]overlay=W-w-48:H-h-48:shortest=1,format=yuv420p[v]" \
-map "[v]" -map 0:a -c:v libx264 -preset medium -crf 17 -c:a copy -movflags +faststart "$OUT"
echo "face bubble added -> $OUT"
