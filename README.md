# Website SEO Auditor (`website-seo-auditor` v2.1)

Bộ **Antigravity Agent Skill** mã nguồn mở giúp tự động chấm điểm website chuẩn SEO theo thang **100 điểm chuẩn Google**, hỗ trợ trọn vẹn cả **website trực tuyến (URL/HTML)** lẫn **ảnh thiết kế giao diện (Figma / Canva / Photoshop / Screenshot) chưa up lên HTML** — chạy **100% cục bộ trên máy cá nhân, không gửi dữ liệu ra ngoài**.

---

## Tính năng nổi bật

- **Chế độ A — Chấm Website Trực Tuyến (3 Động cơ cục bộ):**
  1. **SEO On-page & Technical Crawler (`seo_url_auditor.py`):** Chạy thuần Python 3 (zero-dependency), kiểm tra HTTPS, Security Headers, TTFB, `robots.txt`, `sitemap.xml`, `canonical`, `hreflang`, `<title>`, `<meta description>`, cây Heading `H1–H6`, `alt`/lazy/WebP hình ảnh, liên kết nội bộ/ngoài, Open Graph, Twitter Card, Schema `JSON-LD` và nội dung E-E-A-T.
  2. **Google Lighthouse Cục Bộ (`unlighthouse_bridge.py`):** Tích hợp [**Unlighthouse**](https://github.com/harlan-zw/unlighthouse) chạy trực tiếp trên Google Chrome thật ở máy cá nhân để đo **Performance, Accessibility, Best Practices, Google SEO** và **Core Web Vitals thực tế (`FCP`, `LCP`, `CLS`, `TBT`, `TTI`)**.
  3. **Tự Động Chụp Ảnh Giao Diện (`capture_screenshot.mjs`):** Chụp ảnh màn hình `1280×760` thực tế để Agent đối chiếu thị giác UX/UI và nhúng thẳng vào báo cáo HTML.
- **Chế độ B — Chấm Giao Diện Thiết Kế Từ Ảnh (Pre-HTML SEO Audit):**
  - Chỉ cần dán ảnh mockup Figma/Canva/Photoshop vào khung chat → chấm điểm 5 trụ cột thị giác (Phân cấp Heading H1–H3, Copywriting & SEO Content Readiness, Typography & Tương phản WCAG, CRO & Tín hiệu E-E-A-T, Sẵn sàng Mobile & Technical SEO) + đính kèm **Checklist bàn giao lập trình viên (Dev Handoff)**.
- **Báo cáo HTML tương tác tự chứa (`generate_seo_report.py`):**
  - Biểu đồ tổng điểm `/100`, 4 đồng hồ Google Lighthouse, 5 ô Core Web Vitals, nhúng ảnh đối chiếu Base64, gợi ý sửa cụ thể (**Before → After** kèm code mẫu), bộ lọc lỗi (`Lỗi cần sửa / Cần cải thiện / Đạt chuẩn`) và nút **In / Lưu PDF** chuẩn A4.

---

## Cài đặt nhanh (2 bước)

### Yêu cầu hệ thống
- **Python 3.9+** (có sẵn trên macOS/Linux)
- **Node.js 20+** & **Google Chrome** (dành cho Unlighthouse & chụp ảnh màn hình)

### Bước 1: Tải Skill vào thư mục Global Skills của Antigravity
```bash
git clone https://github.com/nguyenkhanhvan211-lang/website-seo-auditor.git \
  ~/.gemini/config/skills/website-seo-auditor
```

### Bước 2: Cài động cơ Unlighthouse cục bộ (1 dòng lệnh duy nhất)
```bash
bash ~/.gemini/config/skills/website-seo-auditor/scripts/setup_unlighthouse.sh
```

---

## Cách sử dụng

Trong bất kỳ khung chat Antigravity nào, chỉ cần gõ:
- **Chấm URL trực tuyến:**
  ```text
  /website-seo-auditor https://www.amazon.com/
  ```
- **Chấm ảnh giao diện chưa code HTML:**
  *(Dán trực tiếp ảnh thiết kế vào khung chat)* + `/website-seo-auditor Chấm điểm chuẩn SEO giao diện này`

---

## 3 Báo Cáo Mẫu Đi Kèm (`examples/`)

Mở trực tiếp 3 file HTML tự chứa trong thư mục `examples/` để xem chất lượng báo cáo đầu ra:
1. **`examples/sample_report_amazon.html`** — **Amazon.com** *(Mode A: URL + Unlighthouse Chrome thật + Ảnh chụp màn hình — 75/100)*
2. **`examples/sample_report_bbc_design.html`** — **BBC Homepage** *(Mode B: Chấm giao diện Editorial từ ảnh + Dev Handoff — 93/100)*
3. **`examples/sample_report_mystyle_design.html`** — **My Style Thời Trang Nữ** *(Mode B: Chấm bản thiết kế UI chưa code HTML + Mẫu sửa Before→After — 78/100)*

---

## Cấu trúc thư mục (Chuẩn 5 thành phần)

```text
website-seo-auditor/
├── SKILL.md                          # Quy trình vận hành chuẩn (SOP)
├── README.md                         # Tài liệu giới thiệu & cài đặt
├── LICENSE                           # Giấy phép MIT
├── scripts/
│   ├── seo_url_auditor.py            # Engine 1: Quét HTML SEO (Python thuần)
│   ├── unlighthouse_bridge.py        # Engine 2: Cầu nối Unlighthouse (Google Lighthouse cục bộ)
│   ├── capture_screenshot.mjs        # Engine 3: Tự động chụp ảnh giao diện thực tế
│   ├── generate_seo_report.py        # Trình xuất báo cáo HTML tương tác (sẵn sàng In PDF)
│   ├── setup_unlighthouse.sh         # Script cài đặt 1 chạm cho máy mới
│   └── unlighthouse_runner/          # Môi trường chạy @unlighthouse/cli cục bộ
├── references/
│   ├── seo_rubric_url.md             # Thang 100 điểm cho Website trực tuyến (Mode A)
│   ├── seo_rubric_design_image.md    # Thang 100 điểm cho Ảnh giao diện (Mode B)
│   └── unlighthouse_integration.md   # Hướng dẫn tùy chỉnh Unlighthouse nâng cao
├── resources/
│   └── report_schema.json            # Cấu trúc JSON đầu vào báo cáo
└── examples/
    ├── example_audit_workflow.md     # Quy trình mẫu 3 ví dụ (Amazon, BBC, My Style)
    ├── sample_report_amazon.html     # Báo cáo mẫu 1: Amazon.com (Mode A)
    ├── sample_report_bbc_design.html # Báo cáo mẫu 2: BBC Homepage (Mode B)
    └── sample_report_mystyle_design.html # Báo cáo mẫu 3: My Style UI (Mode B)
```

---

## Giấy phép
Phát hành theo giấy phép **MIT License**. Dựa trên hệ sinh thái mã nguồn mở [Unlighthouse](https://github.com/harlan-zw/unlighthouse) (MIT).
