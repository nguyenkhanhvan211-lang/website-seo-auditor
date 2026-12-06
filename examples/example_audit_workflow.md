# 3 Ví Dụ Minh Họa Thực Chiến (`website-seo-auditor` v2.1)

Bộ skill đi kèm **3 báo cáo HTML mẫu thực tế** nằm ngay trong thư mục `examples/` để người dùng xem trước chất lượng đầu ra cho cả **Mode A (Live URL)** và **Mode B (Ảnh giao diện chưa code HTML)**:

| # | Mẫu ví dụ | Chế độ chấm | Kết quả mẫu | Báo cáo HTML đính kèm |
|---:|---|---|---:|---|
| **1** | **Amazon.com** (`https://www.amazon.com/`) | **Mode A** (3 Động cơ: HTML + Unlighthouse + Screenshot) | **75 / 100** (Hạng B) | `examples/sample_report_amazon.html` |
| **2** | **BBC Homepage** *(Ảnh chụp giao diện báo chí)* | **Mode B** (Chấm từ ảnh + Dev Handoff Checklist) | **93 / 100** (Hạng S) | `examples/sample_report_bbc_design.html` |
| **3** | **My Style** *(Bản thiết kế UI Thời trang Nữ)* | **Mode B** (Chấm từ ảnh thiết kế chưa lên HTML) | **78 / 100** (Hạng B) | `examples/sample_report_mystyle_design.html` |

---

## Ví dụ 1 (Mode A — Live URL): Chấm điểm `https://www.amazon.com/`

**Người dùng nhắn:**
> `/website-seo-auditor https://www.amazon.com/`

**Agent chạy song song 3 động cơ cục bộ:**
```bash
# 1. Quét cấu trúc HTML, On-page, Schema, Open Graph, robots.txt & sitemap.xml
python3 ~/.gemini/config/skills/website-seo-auditor/scripts/seo_url_auditor.py \
  --url "https://www.amazon.com/" \
  --out "/tmp/seo_raw_amazon.json"

# 2. Đo Google Lighthouse & Core Web Vitals thật trên Chrome Mobile (Unlighthouse)
python3 ~/.gemini/config/skills/website-seo-auditor/scripts/unlighthouse_bridge.py \
  --site "https://www.amazon.com/" \
  --urls "/" --device mobile \
  --out "/tmp/unlh_amazon.json"

# 3. Chụp ảnh giao diện thực tế 1280x760 để nhúng trực tiếp vào báo cáo
node ~/.gemini/config/skills/website-seo-auditor/scripts/capture_screenshot.mjs \
  --url "https://www.amazon.com/" \
  --out "/tmp/amazon_preview.jpg"
```

**Xuất báo cáo HTML hoàn chỉnh:**
```bash
python3 ~/.gemini/config/skills/website-seo-auditor/scripts/generate_seo_report.py \
  --input "/tmp/seo_scored_amazon.json" \
  --output "SEO_Reports/SEO_Audit_amazon-com.html"
```

**Điểm đắt giá phát hiện được ở Amazon.com:**
- Hạ tầng cực mạnh: **Performance 87/100**, **Best Practices 100/100**, **TBT = 0 ms**, **CLS = 0**, TTFB 64 ms.
- Nhưng bị trừ điểm SEO On-page rõ rệt: **0 thẻ `<h1>`**, **0 khối Schema JSON-LD** trang chủ, thiếu hẳn `Meta Description` trên Mobile (trừ 9đ Google SEO) trong khi Desktop dài 368 ký tự.

---

## Ví dụ 2 (Mode B — Ảnh chụp giao diện Editorial): `BBC Homepage`

**Người dùng nhắn:**
> *(Dán ảnh chụp giao diện trang chủ BBC vào khung chat)*
> `/website-seo-auditor Chấm điểm giao diện này giúp mình`

**Agent thực hiện:**
1. Nhận diện **Mode B** (chấm từ ảnh, không truy cập mạng), đối chiếu 5 trụ cột trong `references/seo_rubric_design_image.md`.
2. Đạt **93 / 100 (Hạng S)** nhờ bố cục lưới 3 cột bất đối xứng (25% – 50% – 25%), **100% văn bản tách rời khỏi hình ảnh**, độ tương phản đen–trắng tối đa (~21:1) và dễ gập 1 cột trên Mobile.
3. Xuất báo cáo `examples/sample_report_bbc_design.html` có nhúng sẵn ảnh đối chiếu + **Checklist 7 mục bàn giao Dev**.

---

## Ví dụ 3 (Mode B — Bản thiết kế UI chưa code HTML): `My Style — Thời Trang Nữ`

**Người dùng nhắn:**
> *(Dán ảnh thiết kế Figma/Canva giao diện thời trang nữ My Style vào khung chat)*
> `/website-seo-auditor Đánh giá bản thiết kế này trước khi gửi lập trình viên code HTML`

**Agent thực hiện:**
1. Khen đúng điểm mạnh: thẩm mỹ Luxury sang trọng (**18/20đ**), Header gọn 5 mục, thanh 4 cam kết Freeship/Đổi trả 7 ngày rất rõ.
2. Chỉ ra chính xác 4 rủi ro SEO/CRO ẩn trước khi code:
   - Tiêu đề Hero (`H1` tương lai) lặp lại y nguyên Logo `"My Style"` mà thiếu từ khóa sản phẩm.
   - Dùng **Hero Slider 4 ảnh** dễ làm chậm LCP trên di động.
   - Nguy cơ lập trình viên cắt dính chữ vào ảnh ở Hero & 3 thẻ Bộ sưu tập.
   - Cần gắn thêm dòng phụ tên danh mục sản phẩm chuẩn SEO (*Đầm công sở, Set Vest, Đầm dự tiệc*) và Social Proof thật.
3. Xuất báo cáo `examples/sample_report_mystyle_design.html` (**78 / 100 — Hạng B**) kèm mẫu sửa **Before → After** và **Checklist 8 mục bàn giao Dev**.
