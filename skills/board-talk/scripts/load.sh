#!/bin/sh
# スキルの読み込み時に、登録されているパターンを差し込むための入口。
# ここが失敗するとスキルごと読み込めなくなるので、何があっても 0 で終わる。
dir=$(dirname "$0")
if command -v python3 >/dev/null 2>&1; then
  python3 "$dir/patterns.py" --data-dir "$1" load 2>/dev/null || echo "（パターンの読み込みに失敗した。パターンなしで進める）"
else
  echo "（Python 3 がないので、パターンは使えない。パターンなしで進める）"
fi
exit 0
