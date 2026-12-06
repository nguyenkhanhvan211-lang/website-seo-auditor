---
name: website-seo-auditor
description: Tự động chấm điểm website chuẩn SEO theo thang 100 điểm chuẩn Google (Technical, On-page, Nội dung E-E-A-T, UX/UI & Chuyển đổi CRO) tích hợp động cơ Google Lighthouse cục bộ (Unlighthouse — chạy trên Chrome thật, 100% an toàn dữ liệu nội bộ, đo Core Web Vitals thực tế LCP/FCP/CLS/TBT và quét đa trang), tự động chụp ảnh giao diện thực tế nhúng vào báo cáo, góp ý chi tiết từng phần kèm mẫu sửa Before -> After hoặc code mẫu, và xuất báo cáo HTML tương tác sẵn sàng in PDF. Hỗ trợ cả 2 chế độ: (1) Nhập đường link website trực tuyến (URL/HTML) và (2) Dán hoặc gửi ảnh chụp giao diện thiết kế (Figma/UI Mockup/Screenshot) chưa up lên HTML. Kích hoạt khi người dùng gửi link website hoặc ảnh giao diện kèm yêu cầu chấm điểm SEO, audit website, kiểm tra chuẩn SEO, đánh giá UX/UI SEO, đo Lighthouse/Core Web Vitals, góp ý giao diện website hoặc tối ưu trang web.
---

# Website SEO Auditor v2.1 — Công Cụ Chấm Điểm Website Chuẩn SEO Toàn Diện

Skill biến Agent thành chuyên gia Audit SEO & UX/CRO chạy **100% cục bộ trên máy (Local-first, không gửi dữ liệu website lên cloud bên thứ 3)**, hỗ trợ trọn vẹn cả **website trực tuyến (URL / file HTML)** lẫn **bản thiết kế giao diện dạng ảnh chưa code HTML**.

---

## 1. Nhận Diện Chế Độ Chấm Điểm (Mode Detection)

| Chế độ | Đầu vào của người dùng | Động cơ & Bộ tiêu chí áp dụng |
|---|---|---|
| **Mode A — Live URL Audit (3 Động cơ)** | Đường link website (`https://...`) | Chạy **song song 3 công cụ cục bộ**: (1) `seo_url_auditor.py` (On-page/Schema/OG/Robots) + (2) `unlighthouse_bridge.py` (Google Lighthouse thật trên Chrome cục bộ) + (3) `capture_screenshot.mjs` (Chụp ảnh giao diện thực tế nhúng vào báo cáo). Chấm 100đ theo `references/seo_rubric_url.md`. |
| **Mode A2 — Local HTML Audit** | Đường dẫn file `.html` cục bộ | Chạy `seo_url_auditor.py --file <path>` + chấm theo `references/seo_rubric_url.md`. |
| **Mode B — UI Mockup / Image Audit** | Dán hoặc gửi ảnh thiết kế (`.png`, `.jpg`, `.webp`) chưa lên HTML | Phân tích thị giác đa phương thức + chấm 100đ theo `references/seo_rubric_design_image.md` + nhúng ảnh đối chiếu + **Checklist bàn giao Dev**. |
| **Mode C — Hybrid Audit** | Gửi **cả URL lẫn ảnh chụp giao diện** | Chạy Mode A + kết hợp phân tích thị giác từ ảnh vào Trụ cột 4 & 5. |

---

## 2. Quy Trình Thực Thi Chuẩn (SOP)

*(Trong các lệnh bên dưới, `<SKILL_DIR>` là thư mục chứa skill này — mặc định `~/.gemini/config/skills/website-seo-auditor`.)*

### Bước 1: Thu thập dữ liệu đầu vào

#### Nếu là Mode A (Live URL — Chạy song song 3 động cơ cục bộ):
1. **Engine 1 — Quét cấu trúc SEO & On-page (Python thuần, ~2 giây):**
   ```bash
   python3 ~/.gemini/config/skills/website-seo-auditor/scripts/seo_url_auditor.py \
     --url "<URL_NGUOI_DUNG>" \
     --out "<ARTIFACT_DIR>/scratch/seo_raw.json"
   ```
2. **Engine 2 — Đo Google Lighthouse & Core Web Vitals thật bằng Unlighthouse trên Chrome cục bộ (~25–50 giây):**
   ```bash
   python3 ~/.gemini/config/skills/website-seo-auditor/scripts/unlighthouse_bridge.py \
     --site "<URL_NGUOI_DUNG>" \
     --urls "/" \
     --device mobile \
     --out "<ARTIFACT_DIR>/scratch/unlh_raw.json"
   ```
   *(Tùy chọn: bỏ `--urls "/"` để quét đa trang theo sitemap, dùng `--desktop` để đo trên máy tính, hoặc `--static-dir` để xuất thêm Dashboard gốc — xem `references/unlighthouse_integration.md`.)*
3. **Engine 3 — Tự động chụp ảnh giao diện thực tế `1280×760` (~5 giây):**
   ```bash
   node ~/.gemini/config/skills/website-seo-auditor/scripts/capture_screenshot.mjs \
     --url "<URL_NGUOI_DUNG>" \
     --out "<ARTIFACT_DIR>/scratch/site_preview.jpg"
   ```
4. Đọc `seo_raw.json`, `unlh_raw.json` và **kiểm tra trực tiếp `site_preview.jpg`** để:
   - Kết hợp quan sát thị giác UX/UI thực tế (bố cục Hero, độ tương phản, popup che nội dung, khoảng trắng) vào đánh giá Trụ cột 4 & 5.
   - Phát hiện trường hợp đặc biệt: nếu website bị chặn mạng (`Connection refused`) hoặc bật cổng **Anti-Bot / CAPTCHA** → **dừng ngay, tuyệt đối không vượt rào hay bịa số liệu**, thông báo trung thực cho người dùng và gợi ý dán ảnh chụp màn hình để chấm theo **Mode B**.

#### Nếu là Mode B (Ảnh giao diện / Mockup chưa up HTML):
1. Quan sát kỹ toàn bộ ảnh người dùng cung cấp (file cục bộ đọc trực tiếp, ảnh dán trong chat phân tích qua thị giác đa phương thức).
2. Bóc tách từng vùng từ trên xuống dưới: Header/Menu, Hero Above the Fold, phân cấp Heading H1/H2/H3, mật độ text HTML vs chữ dính ảnh, độ tương phản màu sắc WCAG, lưới/khoảng trắng, CTA & tín hiệu tin cậy E-E-A-T, Form liên hệ, Footer và khả năng co giãn Mobile.
3. **Nguyên tắc trung thực:** Không bịa các chỉ số máy chủ/Lighthouse khi chỉ có ảnh thiết kế; chấm 100 điểm theo `references/seo_rubric_design_image.md` và kèm **Checklist bàn giao Dev (Technical SEO Handoff)**.

---

### Bước 2: Chấm điểm chi tiết & Đề xuất điều chỉnh cụ thể

Đối chiếu từng tiêu chí trong bộ rubric tương ứng (`references/seo_rubric_url.md` hoặc `references/seo_rubric_design_image.md`). Với **MỖI tiêu chí**, bắt buộc có đủ 4 phần:
1. **Điểm số & Trạng thái:** Điểm đạt / Điểm tối đa + `pass` / `warn` / `fail`.
2. **Hiện trạng thực tế:** Dẫn chứng bằng số liệu đo được từ `seo_raw.json` & `unlh_raw.json` (Mode A) hoặc chi tiết nhìn thấy trên ảnh (Mode B).
3. **Tác động:** Giải thích ngắn gọn ảnh hưởng tới thứ hạng Google hoặc tỷ lệ chuyển đổi.
4. **Gợi ý điều chỉnh cụ thể (Actionable Fix):** Phải có **mẫu sửa trực tiếp (Before → After)**, đoạn code HTML/Meta/Schema JSON-LD hoặc copywriting viết lại sẵn dùng.

---

### Bước 3: Xuất Báo Cáo HTML Tương Tác & Trình Bày Cho Người Dùng

1. Tạo tệp JSON kết quả chấm điểm theo đúng cấu trúc `resources/report_schema.json` (nhúng khối `"lighthouse"` từ `unlh_raw.json` và gắn `"preview_image_path"` trỏ tới `site_preview.jpg` hoặc ảnh mockup để báo cáo tự nhúng Base64).
2. Sinh báo cáo HTML tự chứa (sẵn sàng in PDF, có bộ lọc trạng thái lỗi):
   ```bash
   python3 ~/.gemini/config/skills/website-seo-auditor/scripts/generate_seo_report.py \
     --input "<ARTIFACT_DIR>/scratch/seo_scored.json" \
     --output "<OUTPUT_DIR>/SEO_Audit_<ten_website_hoac_giao_dien>.html"
   ```
   - Mặc định lưu trong thư mục `SEO_Reports/` tại workspace hiện tại.
3. Trong khung chat trả lời người dùng:
   - Hiển thị **Tổng điểm /100**, Xếp hạng `S/A/B/C/D`, bảng điểm 5 trụ cột và **4 điểm Google Lighthouse + Core Web Vitals thực tế** (Mode A).
   - Nêu **Top 3 điểm làm tốt** và **Top 5 việc cần sửa ngay (Quick Wins)**.
   - Gửi đường dẫn bấm mở trực tiếp tệp báo cáo HTML đầy đủ.

---

## 3. Tài Nguyên & Cài Đặt 1 Chạm

- **Cài đặt động cơ Unlighthouse cục bộ (chỉ cần chạy 1 lần sau khi clone/giải nén):**
  ```bash
  bash scripts/setup_unlighthouse.sh
  ```
- **Rubric chấm điểm:** `references/seo_rubric_url.md`, `references/seo_rubric_design_image.md`, `references/unlighthouse_integration.md`
- **Bộ 4 công cụ thực thi:** `scripts/seo_url_auditor.py`, `scripts/unlighthouse_bridge.py`, `scripts/capture_screenshot.mjs`, `scripts/generate_seo_report.py`
- **Schema & 3 Ví dụ mẫu (Amazon, BBC, My Style):** `resources/report_schema.json`, `examples/example_audit_workflow.md`
