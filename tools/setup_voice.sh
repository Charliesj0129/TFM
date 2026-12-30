#!/usr/bin/env bash
# 本機語音與聽寫模型。只在缺少時下載，使用暫存目錄避免中斷後誤認已完成。
set -euo pipefail
cd "$(dirname "$0")/.."
dest="${SF_MODELS:-models}"
mkdir -p "$dest"
base=https://github.com/k2-fsa/sherpa-onnx/releases/download
verify_model() {
    local folder="$1" file
    shift
    for file in "$@"; do
        if [[ ! -s "$folder/$file" ]]; then
            echo "模型不完整，已保留 $folder。可改設 SF_MODELS 到另一個目錄重新下載。" >&2
            exit 1
        fi
    done
}
fetch_model() {
    local release="$1" name="$2" temp
    shift 2
    if [[ ! -e "$dest/$name" ]]; then
        temp=$(mktemp -d "$dest/.download.XXXXXX")
        curl -fLSs --retry 3 "$base/$release/$name.tar.bz2" -o "$temp/model.tar.bz2"
        tar -xjf "$temp/model.tar.bz2" -C "$temp"
        verify_model "$temp/$name" "$@"
        mv -n "$temp/$name" "$dest/"
        # 僅清理這次成功下載的暫存壓縮檔。
        rm "$temp/model.tar.bz2"
        rmdir "$temp"
    fi
    verify_model "$dest/$name" "$@"
    echo "已備妥 $name"
}
fetch_model asr-models sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17 model.int8.onnx tokens.txt

# 舊課 mos-switch 才需要 Kokoro。
if [[ "${1:-}" == --legacy ]]; then
    fetch_model tts-models kokoro-multi-lang-v1_1 model.onnx voices.bin tokens.txt espeak-ng-data dict lexicon-us-en.txt lexicon-zh.txt number-zh.fst
    exit
fi

# Qwen3-TTS 經 faster-qwen3-tts 執行。有 CUDA 時由套件自己取原版權重。
if ! python3 -c 'import faster_qwen3_tts' 2>/dev/null; then
    if [[ "$(uname -sm)" == "Linux x86_64" ]] && ! command -v nvidia-smi >/dev/null; then
        wheel=qwentts_cpp_python-0.5.0+cpu-py3-none-manylinux_2_35_x86_64.whl
        mkdir -p "$dest/wheels"
        curl -fLSs --retry 3 "https://huggingface.co/datasets/andito/qwentts-cpp-python-wheels/resolve/main/whl/cpu/${wheel/+/%2B}" -o "$dest/wheels/$wheel"
        echo "71aefbc34908503cef086dfef2e2549a03d9a0303c50a82562308019e3a9a77d  $dest/wheels/$wheel" | sha256sum -c -
        python3 -m pip install "$dest/wheels/$wheel"
    fi
    python3 -m pip install -r requirements-voice.txt
fi
if python3 -c 'import sys, torch; sys.exit(not torch.cuda.is_available())'; then
    echo "偵測到 CUDA，第一次合成時會下載 Qwen3-TTS 原版權重。"
    exit
fi
fetch_gguf() {
    local name="$1" sum="$2" file="$dest/qwen3-tts/$1"
    mkdir -p "$dest/qwen3-tts"
    if [[ ! -e "$file" ]]; then
        curl -fLSs --retry 5 --retry-all-errors --retry-delay 10 -C - \
            "https://huggingface.co/Serveurperso/Qwen3-TTS-GGUF/resolve/b7ee2e8c7459c3bea99da23e3d178125a7d1713c/$name" -o "$file.part"
        echo "$sum  $file.part" | sha256sum -c - >/dev/null
        mv "$file.part" "$file"
    fi
    echo "已備妥 $name"
}
fetch_gguf qwen-tokenizer-12hz-BF16.gguf cc04d7352ff4cb339435cdccf59cf38e6e92f3cf789bc94a6a1b467093bafa18
fetch_gguf qwen-talker-1.7b-base-Q8_0.gguf 4b9a33a236908dd9435a42f7a396e38038329d053b704342a6413c08544c4fda
fetch_gguf qwen-talker-1.7b-voicedesign-Q8_0.gguf 575610ab1ddcca4dca6bd9a64bcd859d93bbad8764f9cab24e1dbc0c51f62276
