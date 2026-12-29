#!/usr/bin/env bash
# 下載離線語音模型到 models/（約 530 MB，不會進 git）
set -e; cd "$(dirname "$0")/.."; mkdir -p models; cd models
R=https://github.com/k2-fsa/sherpa-onnx/releases/download
for u in tts-models/kokoro-multi-lang-v1_1 asr-models/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17; do [ -d "$(basename $u)" ] || curl -fL "$R/$u.tar.bz2" | tar xj; done
