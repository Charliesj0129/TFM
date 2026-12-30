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
fetch_model tts-models kokoro-multi-lang-v1_1 model.onnx voices.bin tokens.txt espeak-ng-data dict lexicon-us-en.txt lexicon-zh.txt number-zh.fst
fetch_model asr-models sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17 model.int8.onnx tokens.txt
