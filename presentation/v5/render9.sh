#!/bin/sh
# v9.html → PDF (Chrome 필요, QR·글꼴은 렌더 시 네트워크에서 로드)
cd "$(dirname "$0")"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-pdf-header-footer --virtual-time-budget=10000 --print-to-pdf="${1:-v9.pdf}" "file://$PWD/v9.html"
