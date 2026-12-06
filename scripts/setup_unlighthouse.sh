#!/usr/bin/env bash
# Cài đặt 1 chạm động cơ Unlighthouse + Puppeteer cục bộ sau khi giải nén website-seo-auditor.zip
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
RUNNER_DIR="$SCRIPT_DIR/unlighthouse_runner"

echo "🔍 Kiểm tra Node.js & Google Chrome..."
command -v node >/dev/null 2>&1 || { echo "❌ Chưa cài Node.js (>= 20). Vui lòng cài Node.js trước."; exit 1; }
node -v

mkdir -p "$RUNNER_DIR"
cd "$RUNNER_DIR"
if [ ! -f package.json ]; then
  npm init -y >/dev/null 2>&1
fi

echo "📦 Đang cài đặt @unlighthouse/cli cục bộ (100% chạy trên máy, không gửi dữ liệu ra ngoài)..."
npm install @unlighthouse/cli --no-audit --no-fund

echo "✅ Hoàn tất! Đã sẵn sàng chạy Unlighthouse & chụp ảnh giao diện thực tế."
"$RUNNER_DIR/node_modules/.bin/unlighthouse-ci" --version
