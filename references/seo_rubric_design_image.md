# Bộ Tiêu Chí Chấm Điểm Giao Diện Thiết Kế Chuẩn SEO (Mode B: UI Mockup / Image Audit — Thang 100 Điểm)

Bộ tiêu chí này dành riêng cho các website **mới ở dạng bản thiết kế giao diện (Figma, Photoshop, Canva, Wireframe, hoặc ảnh chụp màn hình chưa up lên HTML)**. Khi đánh giá từ ảnh, Agent tập trung vào những gì **nhìn thấy được bằng thị giác** và **khả năng sẵn sàng chuẩn SEO khi bàn giao cho lập trình viên (Dev Handoff)**.

> **Nguyên tắc minh bạch:** Không bịa đặt các chỉ số kỹ thuật không thể thấy từ ảnh (như tốc độ server TTFB, file `robots.txt`, mã JSON-LD). Thay vào đó, chấm điểm 5 trụ cột thị giác & kiến trúc SEO-ready, đồng thời cung cấp **Checklist bàn giao cho Dev (Technical SEO Handoff)** để khi code lên HTML sẽ đạt chuẩn ngay từ đầu.

---

## Trụ cột 1: Cấu trúc phân cấp thông tin & Heading Visual Hierarchy (20 điểm)

| Mã | Tiêu chí | Điểm tối đa | Chuẩn đạt (Pass) | Cảnh báo (Warn) | Lỗi (Fail) |
|---|---|---|---|---|---|
| D1 | **Tiêu đề chính (H1 tương lai) ở vùng Hero** | 6 | Có 1 tiêu đề lớn nổi bật nhất ở màn hình đầu tiên, truyền tải rõ dịch vụ/giá trị + từ khóa chính | Tiêu đề đẹp nhưng quá trừu tượng/hoa mỹ, không chứa từ khóa ngành | Không phân biệt được đâu là H1, hoặc đặt chữ quá nhỏ/ẩn trong ảnh |
| D2 | **Phân cấp Heading thị giác (H1 → H2 → H3)** | 6 | Kích thước chữ, độ đậm và khoảng cách giữa tiêu đề phần (H2) và tiêu đề mục con (H3) phân biệt rõ ràng | Một vài section có cỡ chữ na ná nhau, khó nhận biết cấp bậc | Toàn bộ tiêu đề cùng cỡ chữ hoặc thiếu tiêu đề phân tách các phần |
| D3 | **Bố cục Section & Mạch nội dung (Information Architecture)** | 5 | Các khối nội dung sắp xếp theo hành trình tâm lý người dùng (Vấn đề → Giải pháp → Lợi ích → Bằng chứng → Hành động) | Trình tự các khối chưa mượt, thiếu điểm chuyển tiếp | Sắp xếp rời rạc, dàn trải, người xem không biết đọc từ đâu |
| D4 | **Kiến trúc Điều hướng (Header Menu & Footer)** | 3 | Thanh menu gọn (≤ 7 mục), rõ ràng; Footer có đủ cột liên kết quan trọng (dịch vụ, chính sách, liên hệ) | Menu hơi chật hoặc ảnh chưa thể hiện Footer (ghi chú cần bổ sung) | Menu quá nhiều mục gây rối hoặc thiếu điều hướng cơ bản |

---

## Trụ cột 2: Nội dung, Copywriting & Chuẩn SEO Content Readiness (20 điểm)

| Mã | Tiêu chí | Điểm tối đa | Chuẩn đạt (Pass) | Cảnh báo (Warn) | Lỗi (Fail) |
|---|---|---|---|---|---|
| C1 | **Độ rõ ràng của Đề xuất giá trị (Value Proposition)** | 6 | Trong 3–5 giây nhìn ảnh, hiểu ngay website cung cấp gì, cho ai, khác biệt gì | Có mô tả nhưng còn chung chung, chưa bật lên điểm mạnh | Đọc xong vẫn không hiểu rõ sản phẩm/dịch vụ là gì |
| C2 | **Độ dày & Không gian dành cho Text chuẩn SEO** | 5 | Thiết kế dành đủ không gian cho văn bản thật (HTML text) để Google đọc hiểu (không chỉ toàn hình ảnh/banner chữ chìm) | Ít vùng chữ, có nguy cơ bị Google đánh giá Thin Content khi lên web | Toàn bộ là hình ảnh chứa chữ (text-in-image), rất bất lợi cho SEO |
| C3 | **Tính dễ quét nội dung (Scannability)** | 5 | Văn bản chia đoạn ngắn, có icon minh họa, danh sách gạch đầu dòng, con số nổi bật | Có vài khối chữ hơi dày hoặc căn giữa toàn bộ đoạn văn dài | Tường chữ đặc, khó đọc nhanh trên màn hình |
| C4 | **Nội dung thật vs. Placeholder (Lorem Ipsum)** | 4 | Dùng nội dung thực tế hoặc sát thực tế, dễ kiểm tra độ dài tiêu đề/nút bấm | Còn một số chỗ placeholder cần viết copy trước khi code | Toàn bộ là Lorem Ipsum, chưa đánh giá được ý định tìm kiếm |

---

## Trụ cột 3: UX/UI, Khả năng đọc (Readability) & Thẩm mỹ thị giác (20 điểm)

| Mã | Tiêu chí | Điểm tối đa | Chuẩn đạt (Pass) | Cảnh báo (Warn) | Lỗi (Fail) |
|---|---|---|---|---|---|
| U1 | **Typography & Khả năng đọc (Font, Cỡ chữ, Line-height)** | 6 | Tối đa 2–3 họ font hài hòa, chữ thân bài đủ lớn, giãn dòng thoáng, dễ đọc tiếng Việt không lỗi dấu | Font đẹp nhưng chữ phụ/mô tả hơi nhỏ hoặc giãn dòng hơi sát | Quá nhiều font, chữ quá nhỏ, khó đọc hoặc lỗi hiển thị dấu tiếng Việt |
| U2 | **Độ tương phản màu sắc (Color Contrast — WCAG)** | 5 | Chữ và nút CTA nổi bật rõ trên nền (đặc biệt chữ đè trên ảnh có lớp phủ tối/sáng hợp lý) | Một số đoạn chữ xám nhạt trên nền trắng hoặc chữ trên ảnh hơi khó đọc | Chữ chìm vào nền, tương phản kém gây mỏi mắt |
| U3 | **Khoảng trắng (Whitespace), Căn lề & Grid** | 5 | Bố cục thoáng, căn lề thẳng hàng theo lưới (grid), khoảng cách giữa các section đồng nhất | Một vài khối hơi sát nhau hoặc căn lề chưa đều giữa các card | Chật chội, lộn xộn, thiếu lưới căn chỉnh |
| U4 | **Chất lượng hình ảnh & Tính nhất quán thương hiệu** | 4 | Ảnh sắc nét, đồng bộ phong cách/màu sắc thương hiệu, hỗ trợ đúng ngữ cảnh nội dung | Ảnh stock hơi đại trà hoặc tỷ lệ khung ảnh chưa đồng đều | Ảnh vỡ, lệch phong cách hoặc gây nhiễu nội dung chính |

---

## Trụ cột 4: Tối ưu chuyển đổi (CRO), CTA & Tín hiệu tin cậy E-E-A-T (20 điểm)

| Mã | Tiêu chí | Điểm tối đa | Chuẩn đạt (Pass) | Cảnh báo (Warn) | Lỗi (Fail) |
|---|---|---|---|---|---|
| R1 | **Nút kêu gọi hành động (CTA) chính ở Above the Fold** | 6 | Nút CTA chính nổi bật bằng màu nhấn, động từ rõ lợi ích (vd: "Nhận tư vấn miễn phí", "Đặt lịch ngay"), vị trí dễ thấy | Có CTA nhưng màu sắc chìm hoặc chữ quá chung chung ("Xem thêm", "Click here") | Không thấy CTA ở màn hình đầu tiên |
| R2 | **Bằng chứng xã hội & Tín hiệu tin cậy (Trust & E-E-A-T)** | 6 | Có đánh giá khách hàng, logo đối tác/báo chí, số liệu thành tích, hình ảnh đội ngũ thật, chứng chỉ/giấy phép | Có 1–2 yếu tố tin cậy nhưng còn mờ nhạt | Không có bất kỳ yếu tố tạo niềm tin nào |
| R3 | **Luồng chuyển đổi & Biểu mẫu (Form / Liên hệ)** | 5 | Form ngắn gọn (3–5 trường), có thông tin liên hệ nhanh (Hotline/Zalo/Email/Địa chỉ), phân bổ CTA hợp lý cuối các phần | Form hơi nhiều trường hoặc thiếu cam kết bảo mật/phản hồi nhanh | Thiếu điểm chạm chuyển đổi rõ ràng |
| R4 | **Điểm nhấn giữ chân người dùng (FAQ / So sánh / Quy trình)** | 3 | Có mục Quy trình làm việc, Bảng giá/Gói dịch vụ hoặc Câu hỏi thường gặp (rất tốt cho cả CRO lẫn FAQ Schema SEO) | Có một phần nhưng trình bày chưa rõ ràng | Thiếu thông tin giải tỏa thắc mắc trước khi khách quyết định |

---

## Trụ cột 5: Tính sẵn sàng cho Technical SEO & Mobile Responsive khi lên Code (20 điểm)

| Mã | Tiêu chí | Điểm tối đa | Chuẩn đạt (Pass) | Cảnh báo (Warn) | Lỗi (Fail) |
|---|---|---|---|---|---|
| M1 | **Khả năng co giãn lên Mobile (Mobile-First Adaptability)** | 6 | Bố cục dạng lưới 2–3–4 cột dễ gập thành 1 cột trên điện thoại, bảng biểu/card gọn gàng | Một vài khối đồ họa phức tạp hoặc bảng nhiều cột sẽ khó xem trên mobile nếu không thiết kế bản mobile riêng | Thiết kế quá phụ thuộc vào đồ họa cố định ngang, dễ vỡ hoàn toàn trên mobile |
| M2 | **Hiệu năng tiềm năng (Core Web Vitals / LCP & CLS Readiness)** | 5 | Hero nhẹ nhàng, không lạm dụng slider nặng/video nền lớn/hiệu ứng rối mắt gây chậm LCP | Có nhiều ảnh lớn ở Hero hoặc carousel nhiều slide cần tối ưu WebP + preload | Thiết kế quá nặng media ở đầu trang, nguy cơ rớt điểm tốc độ cao |
| M3 | **Tách bạch Text HTML & Đồ họa (SEO-Friendly Assets)** | 5 | Chữ tiêu đề, nút bấm, số liệu được thiết kế để code bằng HTML/CSS thuần; ảnh chỉ dùng cho minh họa | Có vài banner/infographic nhúng chữ trực tiếp vào ảnh | Phần lớn chữ nằm chết trong ảnh thiết kế |
| M4 | **Cấu trúc hỗ trợ Schema & Liên kết nội bộ** | 4 | Có các khối dễ gắn Schema (FAQ, Reviews, Breadcrumbs, Địa chỉ LocalBusiness, Blog/Bài viết liên quan) | Mới có khung giới thiệu cơ bản, chưa thấy chỗ cho Blog/FAQ/Internal links | Trang đóng kín, không có lối mở cho nội dung SEO mở rộng |
