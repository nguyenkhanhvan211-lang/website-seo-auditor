# Tích Hợp Unlighthouse (`harlan-zw/unlighthouse`) — Động Cơ Google Lighthouse Cục Bộ

## 1. Nguồn mã nguồn & Kiến trúc tích hợp
- **Dự án mã nguồn mở gốc (MIT License):** https://github.com/harlan-zw/unlighthouse
- **Cài đặt 1 chạm:** Chạy `bash scripts/setup_unlighthouse.sh` để cài `@unlighthouse/cli` vào `scripts/unlighthouse_runner/`.
- **Script cầu nối Python:** `scripts/unlighthouse_bridge.py`
- **Trình duyệt đo thực tế:** Tự động nhận diện Google Chrome / Chromium cài sẵn trên máy (hoặc tùy chỉnh qua biến môi trường `CHROME_PATH`).

## 2. Bảo mật & Quyền riêng tư dữ liệu
- **100% chạy cục bộ (Local-first):** Unlighthouse khởi chạy Chrome headless ngay trên máy cá nhân, không gửi URL nội bộ, kết quả hay dữ liệu khách hàng lên bất kỳ dịch vụ đám mây bên thứ 3 nào.
- **Giấy phép MIT** minh bạch.
- Thư mục tạm chứa dữ liệu quét được tự động dọn sạch sau khi trích xuất JSON (trừ khi người dùng chỉ định `--static-dir` để giữ lại Dashboard tĩnh).

## 3. Các lệnh thực thi thường dùng

### Quét nhanh chuẩn Mobile (mặc định, đo Google Lighthouse thật)
```bash
python3 ~/.gemini/config/skills/website-seo-auditor/scripts/unlighthouse_bridge.py \
  --site "https://www.amazon.com/" \
  --urls "/" \
  --device mobile \
  --out "/tmp/unlh_result.json"
```

### Quét trên Desktop
```bash
python3 ~/.gemini/config/skills/website-seo-auditor/scripts/unlighthouse_bridge.py \
  --site "https://www.amazon.com/" \
  --urls "/" \
  --device desktop \
  --out "/tmp/unlh_desktop.json"
```

### Quét nhiều trang con cụ thể cùng lúc
```bash
python3 ~/.gemini/config/skills/website-seo-auditor/scripts/unlighthouse_bridge.py \
  --site "https://example.com" \
  --urls "/,/about,/contact" \
  --out "/tmp/unlh_pages.json"
```

### Xuất kèm Dashboard tĩnh tương tác gốc của Unlighthouse
```bash
python3 ~/.gemini/config/skills/website-seo-auditor/scripts/unlighthouse_bridge.py \
  --site "https://example.com" \
  --static-dir "./unlighthouse_dashboard" \
  --out "/tmp/unlh_static.json"
```
*(Mở lại bằng `npx sirv-cli ./unlighthouse_dashboard/.unlighthouse` nếu cần xem giao diện gốc của Unlighthouse.)*
