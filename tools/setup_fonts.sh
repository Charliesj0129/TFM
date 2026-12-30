#!/usr/bin/env bash
# 只下載缺少的原字與授權。產出的課堂只帶用到的字。
set -euo pipefail
cd "$(dirname "$0")/.."
dest=work/fonts
mkdir -p "$dest"
fetch_font_file() {
    local path="$1" target="$dest/$2" temp
    if [[ ! -s "$target" ]]; then
        if [[ -e "$target" ]]; then
            echo "請先檢查空檔 $target，已保留原檔。" >&2
            exit 1
        fi
        temp=$(mktemp "$dest/.fetch.XXXXXX")
        curl -fLSs --retry 3 "https://raw.githubusercontent.com/google/fonts/main/ofl/$path" -o "$temp"
        test -s "$temp"
        mv -n "$temp" "$target"
    fi
    echo "已備妥 $target"
}
fetch_font_file iansui/Iansui-Regular.ttf Iansui-Regular.ttf
fetch_font_file iansui/OFL.txt iansui-OFL.txt
fetch_font_file chirongoroundtc/ChironGoRoundTC%5Bwght%5D.ttf ChironGoRoundTC.ttf
fetch_font_file chirongoroundtc/OFL.txt chiron-OFL.txt
