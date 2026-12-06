#!/bin/sh
# v8.html → PDF (Chrome 필요, QR·글꼴은 렌더 시 네트워크에서 로드)
cd "$(dirname "$0")"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-pdf-header-footer --virtual-time-budget=10000 --print-to-pdf="${1:-v8.pdf}" "file://$PWD/v8.html"
