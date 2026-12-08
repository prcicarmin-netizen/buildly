#!/bin/bash
# One-time per session: fetch the free Kokoro TTS model, voices, vocab and pronunciation dictionary (all from github.com).
set -e
K=${KOKORO_DIR:-/home/claude/kokoro}
mkdir -p $K && cd $K
[ -f kokoro-v1.0.onnx ] || curl -sSL -o kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -f voices-v1.0.bin ] || curl -sSL -o voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
[ -d kokoro-onnx ] || git clone -q --depth 1 https://github.com/thewh1teagle/kokoro-onnx
[ -d misaki ] || git clone -q --depth 1 https://github.com/hexgrad/misaki
python3 -c "import onnxruntime, numpy, scipy, PIL; print('setup ok')"
