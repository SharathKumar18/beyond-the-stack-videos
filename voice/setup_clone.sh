#!/usr/bin/env bash
# Sharath's cloned voice (ZipVoice via sherpa-onnx, all downloads from GitHub). Usage: bash setup_clone.sh <python-of-venv>
set -e
PY=${1:-$HOME/.faceless-shorts/venv/bin/python}; D=$HOME/.faceless-shorts/clone; mkdir -p $D
$PY -m pip install -q "sherpa-onnx==1.12.30" soundfile numpy scipy
G=https://github.com/k2-fsa/sherpa-onnx/releases/download
[ -f $D/sherpa-onnx-zipvoice-distill-int8-zh-en-emilia/decoder.int8.onnx ] || { curl -sSL --retry 3 -o $D/zv.tar.bz2 $G/tts-models/sherpa-onnx-zipvoice-distill-int8-zh-en-emilia.tar.bz2 && tar xjf $D/zv.tar.bz2 -C $D && rm $D/zv.tar.bz2; }
[ -s $D/vocos_24khz.onnx ] || curl -sSL --retry 3 -o $D/vocos_24khz.onnx $G/vocoder-models/vocos_24khz.onnx
cp "$(dirname "$0")/sharath_prompt.wav" "$(dirname "$0")/sharath_prompt.txt" $D/
echo "clone voice ready in $D"
