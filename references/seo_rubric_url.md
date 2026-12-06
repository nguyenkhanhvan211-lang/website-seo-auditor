# Bộ Tiêu Chí Chấm Điểm Website Chuẩn SEO (Mode A: Live URL / HTML — Thang 100 Điểm)

Bộ tiêu chí này đánh giá toàn diện một website đang hoạt động (URL live hoặc mã nguồn HTML) dựa trên hướng dẫn mới nhất của Google Search Essentials, E-E-A-T và chuẩn UX/CRO hiện đại.

---

## Xếp hạng tổng thể (Grading Scale)

| Tổng điểm | Xếp hạng | Đánh giá tổng quan |
|---|---|---|
| **90 – 100** | **S (Xuất sắc)** | Chuẩn SEO cao cấp, chỉ cần tinh chỉnh nhỏ để duy trì top. |
| **80 – 89** | **A (Tốt)** | Nền tảng vững chắc, còn một vài cơ hội tối ưu tăng trưởng. |
| **65 – 79** | **B (Khá)** | Đạt mức cơ bản nhưng còn nhiều lỗ hổng ảnh hưởng thứ hạng/chuyển đổi. |
| **50 – 64** | **C (Trung bình)** | Thiếu nhiều yếu tố quan trọng, cần kế hoạch sửa lỗi ưu tiên. |
| **< 50** | **D / F (Yếu)** | Có lỗi nghiêm trọng cản trở Google index hoặc gây mất khách hàng. |

---

## Trụ cột 1: Technical SEO & Hiệu năng (25 điểm)

| Mã | Tiêu chí | Điểm tối đa | Chuẩn đạt (Pass) | Cảnh báo (Warn) | Lỗi (Fail) |
|---|---|---|---|---|---|
| T1 | **HTTPS & Bảo mật cơ bản** | 4 | Dùng HTTPS, redirect HTTP→HTTPS sạch, không mixed content | HTTPS nhưng thiếu header bảo mật cơ bản | Dùng HTTP hoặc lỗi SSL |
| T2 | **Khả năng thu thập & Index (`robots.txt`, `sitemap.xml`, Meta Robots)** | 5 | Có `robots.txt` hợp lệ, có `sitemap.xml`, trang không bị `noindex` ngoài ý muốn | Thiếu `sitemap.xml` hoặc `robots.txt` sơ sài | Bị chặn `noindex`/`Disallow: /` ngoài ý muốn |
| T3 | **Canonical URL & Cấu trúc URL thân thiện** | 4 | Có thẻ `rel="canonical"` hợp lệ, URL ngắn gọn, chữ thường, dùng dấu `-`, không tham số rác | Thiếu canonical hoặc URL hơi dài | Canonical trỏ sai/lỗi, URL chứa ký tự lạ/id vô nghĩa |
| T4 | **Tốc độ phản hồi (TTFB) & Trọng lượng trang** | 5 | TTFB < 0.8s, HTML gọn, tài nguyên không quá nặng | TTFB 0.8s–1.8s hoặc nhiều script/CSS chặn hiển thị | TTFB > 1.8s, tải chậm nặng nề |
| T5 | **Tối ưu tài nguyên Media & Render-blocking** | 4 | Ảnh có `loading="lazy"`, khai báo `width/height` chống CLS, dùng WebP/AVIF, JS dùng `defer/async` | Một phần ảnh thiếu lazy/kích thước hoặc còn nhiều PNG/JPG nặng | Toàn bộ ảnh nặng không tối ưu, nhiều script chặn render |
| T6 | **Khai báo ngôn ngữ & Charset (`lang`, `charset`, `viewport`)** | 3 | Đủ `<html lang="...">`, `UTF-8`, `viewport` chuẩn mobile | Thiếu 1 trong 3 thẻ (thường thiếu `lang`) | Thiếu `viewport` khiến vỡ giao diện mobile |

---

## Trụ cột 2: On-page SEO & Cấu trúc ngữ nghĩa (25 điểm)

| Mã | Tiêu chí | Điểm tối đa | Chuẩn đạt (Pass) | Cảnh báo (Warn) | Lỗi (Fail) |
|---|---|---|---|---|---|
| O1 | **Thẻ Title (`<title>`)** | 5 | Độ dài 50–60 ký tự, chứa từ khóa chính gần đầu, hấp dẫn click, duy nhất | Quá ngắn (<35) hoặc hơi dài (61–75 ký tự), chưa nổi bật lợi ích | Thiếu `<title>` hoặc chung chung kiểu "Home / Untitled" |
| O2 | **Thẻ Meta Description** | 4 | Độ dài 135–160 ký tự, tóm tắt đúng nội dung, có từ khóa & CTA nhẹ | Quá ngắn (<100) hoặc quá dài (>170) bị cắt chữ | Thiếu Meta Description |
| O3 | **Thẻ H1 (Tiêu đề chính)** | 5 | Duy nhất 1 thẻ `<h1>`, rõ ràng, khớp Search Intent, độ dài 20–70 ký tự | Có 2 thẻ H1 hoặc H1 quá chung chung ("Chào mừng...") | Không có H1 hoặc nhồi nhiều H1 (logo cũng đặt H1) |
| O4 | **Hệ thống Heading H2–H6 (Hierarchy)** | 4 | Phân cấp logic H1 → H2 → H3, giúp quét nội dung dễ dàng | Có nhảy cấp nhẹ (H1 nhảy thẳng H4) hoặc lạm dụng heading để tạo style chữ | Không có cấu trúc H2/H3, nội dung thành khối chữ đặc |
| O5 | **Tối ưu hình ảnh (Thuộc tính `alt` & Tên file)** | 4 | ≥ 90% ảnh nội dung có `alt` mô tả chính xác, tự nhiên | 50–89% ảnh có `alt` hoặc `alt` nhồi nhét từ khóa | < 50% ảnh có `alt` hoặc toàn bộ thiếu `alt` |
| O6 | **Liên kết nội bộ & Liên kết ngoài (Internal/External Links)** | 3 | Có liên kết nội bộ điều hướng hợp lý, anchor text rõ nghĩa, không link rỗng (`#` tràn lan) | Anchor text chung chung ("xem thêm", "tại đây") nhiều | Không có liên kết nội bộ hoặc nhiều link hỏng/rỗng |

---

## Trụ cột 3: Nội dung, Search Intent & E-E-A-T (20 điểm)

| Mã | Tiêu chí | Điểm tối đa | Chuẩn đạt (Pass) | Cảnh báo (Warn) | Lỗi (Fail) |
|---|---|---|---|---|---|
| C1 | **Đáp ứng ý định tìm kiếm (Search Intent) & Độ sâu nội dung** | 6 | Nội dung giải quyết đúng vấn đề người dùng tìm, đủ chiều sâu (>300 từ với trang đích, >800 từ với bài blog), rõ ràng mạch lạc | Nội dung hơi mỏng hoặc dàn trải, chưa trả lời thẳng câu hỏi chính | Thin content (quá ít chữ), sao chép hoặc lạc đề |
| C2 | **Tín hiệu E-E-A-T (Kinh nghiệm, Chuyên môn, Uy tín, Tin cậy)** | 6 | Rõ tác giả/tổ chức, thông tin liên hệ thật, chứng chỉ/giải thưởng/case study, chính sách bảo mật/điều khoản | Có thông tin doanh nghiệp nhưng thiếu bằng chứng chuyên môn hoặc trang Giới thiệu/Liên hệ mờ nhạt | Ẩn danh hoàn toàn, thiếu thông tin liên hệ/chính sách |
| C3 | **Tính dễ đọc & Định dạng nội dung (Scannability)** | 4 | Đoạn văn ngắn (2–4 dòng), có bullet points, bảng biểu, in đậm ý chính | Đoạn văn dài trung bình, ít điểm nhấn thị giác | Tường chữ dày đặc (wall of text), khó đọc |
| C4 | **Độ mới & Ngôn ngữ tự nhiên (Không nhồi nhét từ khóa)** | 4 | Văn phong tự nhiên, chuyên nghiệp, thông tin cập nhật, không lỗi chính tả | Hơi lặp từ khóa hoặc thông tin cũ chưa cập nhật | Nhồi nhét từ khóa (keyword stuffing), lỗi chính tả nhiều |

---

## Trụ cột 4: UX/UI, Mobile-First & Core Web Vitals Readiness (15 điểm)

| Mã | Tiêu chí | Điểm tối đa | Chuẩn đạt (Pass) | Cảnh báo (Warn) | Lỗi (Fail) |
|---|---|---|---|---|---|
| U1 | **Màn hình đầu tiên (Above the Fold) & Đề xuất giá trị** | 5 | Nhìn vào 3 giây đầu hiểu ngay: Trang làm gì? Cho ai? Hành động tiếp theo là gì? | Tiêu đề rõ nhưng thiếu phụ đề hoặc CTA bị đẩy xuống dưới | Rối mắt, slider mờ nhạt, không biết website bán/cung cấp gì |
| U2 | **Điều hướng (Navigation) & Kiến trúc thông tin** | 4 | Menu gọn (≤ 7 mục chính), phân nhóm logic, dễ tìm thông tin, có Footer đầy đủ | Menu hơi nhiều mục hoặc thiếu breadcrumbs/tìm kiếm ở site lớn | Menu rối, ẩn khó thấy hoặc quá nhiều tầng gây lạc hướng |
| U3 | **Trải nghiệm Mobile & Khả năng tiếp cận (Accessibility)** | 6 | Responsive tốt, cỡ chữ dễ đọc (≥16px), nút bấm dễ chạm, độ tương phản tốt, không popup che kín màn hình | Một vài chi tiết chữ nhỏ hoặc tương phản chưa tối ưu | Tràn ngang mobile, popup gây phiền (intrusive interstitials) |

---

## Trụ cột 5: Chuyển đổi (CRO), Tín hiệu tin cậy & Social/Schema (15 điểm)

| Mã | Tiêu chí | Điểm tối đa | Chuẩn đạt (Pass) | Cảnh báo (Warn) | Lỗi (Fail) |
|---|---|---|---|---|---|
| S1 | **Structured Data (Schema.org / JSON-LD)** | 5 | Có JSON-LD phù hợp loại trang (Organization, LocalBusiness, Article, Product, FAQ, BreadcrumbList...) | Có schema rất cơ bản (chỉ WebSite) | Không có bất kỳ Schema/JSON-LD nào |
| S2 | **Open Graph & Twitter Card (Chia sẻ MXH)** | 4 | Đủ `og:title`, `og:description`, `og:image`, `og:url`, `twitter:card` | Thiếu `og:image` hoặc `twitter:card` | Không có thẻ chia sẻ MXH (chia sẻ link ra bị lỗi ảnh/tiêu đề) |
| S3 | **Kêu gọi hành động (CTA) & Tối ưu chuyển đổi (CRO)** | 6 | CTA nổi bật, rõ lợi ích, lặp lại hợp lý theo hành trình đọc, form ngắn gọn kèm cam kết/social proof (đánh giá, con số thực tế) | Có CTA nhưng màu sắc chìm hoặc lời kêu gọi chung chung ("Gửi", "Liên hệ") | Không có CTA rõ ràng hoặc form quá dài gây bỏ trang |
