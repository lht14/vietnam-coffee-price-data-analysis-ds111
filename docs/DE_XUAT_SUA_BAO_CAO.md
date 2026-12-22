# Đề xuất sửa báo cáo theo yêu cầu giảng viên

Báo cáo gốc: *Nhom08_Bao_cao*, bản 2 ngày 18/12/2026, đúng 10 trang (trang 1–10, chưa kể tài liệu tham khảo và phụ lục).
Mỗi mục dưới đây gồm: vị trí, câu hiện tại, câu thay thế viết sẵn, và chỗ cắt bù nếu câu mới dài hơn. Mọi số đều lấy từ notebook (ghi kèm nguồn).
Mã yêu cầu (A2, B2…) theo `docs/YEU_CAU_GIANG_VIEN.md`.

## 1. Mục 3.1 – Nhãn Regression (E1)

**Câu hiện tại:**
> Bài toán được xây dựng dưới dạng hồi quy nhằm dự đoán giá cà phê của từng tỉnh tại phiên t, chỉ sử dụng thông tin đến hết phiên t − 1.

**Thay bằng:**
> Bài toán thuộc loại **Regression – hồi quy**, nhằm dự đoán giá cà phê (VND/kg) của từng tỉnh tại phiên t, chỉ sử dụng thông tin đến hết phiên t − 1.

Dài thêm vài chữ, không cần cắt.

## 2. Mục 3.2 – Xử lý theo 5 bước và cơ sở của đặc trưng (B1, B2)

**Câu hiện tại (đoạn 1):**
> Các đặc trưng gồm giá trễ, trung bình giá 7 phiên, mức thay đổi giá, biến thị trường trễ, thời tiết trễ, cờ đánh dấu dữ liệu thiếu và thứ trong tuần. Việc sàng lọc dựa trên phương sai, tương quan Spearman, ANOVA và hiểu biết lĩnh vực.

**Thay bằng:**
> Dữ liệu được xử lý theo 5 bước: (1) khuyết: tạo cờ đánh dấu ô thiếu rồi điền sáu biến thị trường bằng giá trị gần nhất trước đó (forward-fill); (2) định dạng: ép kiểu ngày và số, giá trị không đọc được chuyển thành ô trống (0 ô); (3) đặc trưng: tạo giá trễ, trung bình giá 7 phiên, biến thị trường trễ và thứ trong tuần, biến đổi Robusta từ USD/tấn sang VND/kg và gom 8 loại thời tiết thành 2 nhóm; (4) mã hóa One-Hot cho tỉnh và thứ trong tuần; (5) loại bỏ 28 dòng chưa đủ 7 phiên lịch sử và 5 đặc trưng có phương sai thấp, trùng thông tin hoặc không có bằng chứng liên quan đến giá. Giá trễ và dự báo bằng giá phiên trước dựa theo Hyndman và Athanasopoulos [3]; trung bình 7 phiên, cờ khuyết và One-Hot theo tài liệu môn học [4].

Câu "Giá trị thiếu của sáu biến thị trường được điền bằng giá trị gần nhất trước đó (forward-fill)." ở đoạn 2 đã nằm trong bước (1), nên **xóa câu đó** để bù độ dài.
Bảng đầy đủ "Cơ sở của từng đặc trưng" nằm ở NB04 (cuối Bước 3). Không đưa bảng vào báo cáo vì giới hạn 10 trang.

**Còn thiếu nguồn ([CẦN TRÍCH DẪN] trong NB04):** quan hệ giá Robusta – giá nội địa; vai trò của tỷ giá, diesel, Brent; thứ trong tuần; gom nhóm thời tiết; giờ lấy dữ liệu thời tiết. Nhóm cần tìm tài liệu hoặc giữ cách diễn đạt "dựa trên bằng chứng trong dữ liệu" kèm số.

## 3. Mục 3.2 – Lý do dùng One-Hot (B3)

**Thêm sau đoạn vừa sửa:**
> One-Hot được dùng vì tỉnh là biến danh nghĩa, không có thứ tự. Khi thử Label Encoding trên tập kiểm định với cùng cấu hình, RMSE của Random Forest gần như không đổi (655 so với 652 VND/kg), còn Linear Regression kém xa tham chiếu 802 VND/kg ở cả hai cách (1.519 và 1.462), nên nhóm giữ One-Hot.

Nguồn: NB05, bảng "One-Hot hay Label Encoding".
**Cắt bù:** ở mục 3.3, xóa câu "Cấu hình được chọn sau đó được huấn luyện lại trên toàn bộ tập huấn luyện." (mục 5.3 đã nói "Sau khi khóa cấu hình, hai mô hình được huấn luyện lại trên toàn bộ 432 quan sát").

## 4. Mục 4 – Hai kết quả thăm dò có giá trị nhất (C1, C2)

Mục 4.1 và 4.2 đã có đủ số, chỉ cần đổi cách trình bày cho nổi bật. Nguồn: NB03, mục "Kết quả thăm dò có giá trị nhất".

**Mục 4.1, câu hiện tại:**
> ANOVA trên giá gốc không phát hiện khác biệt giữa các tỉnh (p = 0,442). Sau khi trừ giá trung bình cùng ngày, yếu tố tỉnh giải thích khoảng 94% biến thiên của phần chênh lệch (η² = 0,94; p < 0,001). Do đó, biến region nên được giữ trong mô hình.

**Thay bằng:**
> **Kết quả thăm dò quan trọng nhất:** giá bốn tỉnh trông như không khác nhau (ANOVA trên giá gốc: p = 0,442), nhưng thực ra có thứ bậc cố định. Sau khi trừ giá trung bình cùng ngày, yếu tố tỉnh giải thích khoảng 94% phần chênh lệch (η² = 0,94; p < 0,001): Lâm Đồng thấp nhất ở 161/161 ngày, Đắk Nông cao nhất hoặc đồng hạng cao nhất ở 161/161 ngày, hai tỉnh cách nhau trung bình 672 VND/kg. Khi thu mua liên tỉnh, có thể so chi phí vận chuyển với mức chênh này; biến region được giữ trong mô hình.

**Mục 4.2, câu hiện tại:**
> Vì vậy, không nên chọn biến thời tiết chỉ dựa vào tương quan trên mức giá.

**Thay bằng:**
> **Kết quả thứ hai:** độ ẩm có vẻ liên quan đến giá, nhưng quan hệ đó biến mất khi xét thay đổi theo ngày (r giảm từ 0,51 xuống 0,02), trong khi Robusta vẫn còn 0,50. Vì vậy nên theo dõi giá Robusta, không dựa vào thời tiết hằng ngày, và không chọn biến thời tiết chỉ dựa vào tương quan trên mức giá.

**Cắt bù:** ở mục 4.1, câu "Như vậy, giá phiên trước chứa nhiều thông tin về mức giá hiện tại, trong khi mức thay đổi ít phụ thuộc vào thay đổi của ngày trước." có thể rút còn "Giá phiên trước vì vậy chứa nhiều thông tin về giá hiện tại."

## 5. Biểu đồ nên thay hoặc thêm (D4, D5, D6)

| Hình | Đề xuất | Lý do |
|---|---|---|
| Hình 3 (dưới) | Có thể thay phần dưới (đường chênh lệch theo ngày) bằng **biểu đồ cột chênh lệch trung bình của từng tỉnh** (NB03 mục 1.6) | So sánh giữa các tỉnh nên dùng cột (D5); hình cột nhỏ hơn nên tiết kiệm chỗ |
| Thêm (tùy chọn) | **Cột giá trung bình tháng nhóm theo quý** (NB03 mục 1.5) | Đáp ứng D6. Chỉ thêm nếu cắt được khoảng 1/4 trang, ví dụ bỏ Bảng 2 (xem dưới) |
| Hình 3–6 | Giữ nguyên nội dung và số liệu; ảnh mới xuất từ notebook đã vẽ bằng `DataFrame.plot()` / pyplot từ bảng nhỏ | Đáp ứng D4 |

**Chỗ cắt nếu thêm hình:** Bảng 2 (giá trị thiếu theo cột) có thể thay bằng một câu, vì Hình 4 và mục 4.3 đã có các số chính:
> Bộ dữ liệu có 197 ô trống ở 8/12 cột: Brent 112 ô (17,39%), Robusta 52 ô (8,07%), mỗi cột tỷ giá 8 ô (1,24%) và mỗi cột thời tiết 3 ô (0,47%).

## 6. Mục 7.1 – Mục tiêu dashboard và mô hình dữ liệu (D1, D3)

**Câu hiện tại:**
> Mô hình Random Forest được dùng để dự báo giá phiên kế tiếp cho bốn tỉnh. Kết quả phân tích và dự báo được trình bày trên dashboard Microsoft Power BI để hỗ trợ theo dõi giá.

**Thay bằng (nhóm chỉnh lại theo dashboard thật):**
> Dashboard Microsoft Power BI giúp người thu mua theo dõi giá bốn tỉnh và biết khi nào có thể tin vào dự báo. **Mục tiêu (Goal):** hỗ trợ quyết định mua bán bằng giá tham khảo cho phiên kế tiếp. **Thước đo (Metric):** RMSE trên giai đoạn kiểm thử của Random Forest so với cách lấy giá phiên trước. **Kết quả then chốt (Key Result):** RMSE 777 so với 781 VND/kg, nên dashboard luôn hiển thị dự báo kèm giá phiên trước. Dữ liệu được xuất từ notebook đánh giá thành hai file CSV; trong Power BI, nhóm tách bảng ngày, bảng tỉnh và hai bảng sự kiện (giá theo tỉnh – ngày, giá thị trường theo ngày) rồi nối quan hệ 1–n.

Câu cuối mô tả mô hình dữ liệu: **nhóm chỉ giữ nếu dashboard thật làm đúng như vậy**.
**Cắt bù:** ở mục 6.3, bỏ câu "RMSE của Random Forest tương đương 0,85% giá trung bình, gần bằng tham chiếu (0,86%), nên giá phiên trước đã chứa phần lớn thông tin dự đoán được từ dữ liệu hiện có." vì mục 7.2 đã nhắc lại gần nguyên văn ("tương đương 0,85% giá trung bình… giá phiên trước đã chứa phần lớn thông tin…").

## 7. Mục 7.2 – Kịch bản đến quyết định (A2)

**Thêm vào cuối đoạn thứ hai của 7.2:**
> Từ kết quả này, nhóm đề xuất: dùng giá phiên trước làm tham chiếu chính, theo dõi giá Robusta thay vì thời tiết hằng ngày, và khi thu mua liên tỉnh so chi phí vận chuyển với mức chênh khoảng 672 VND/kg giữa Đắk Nông và Lâm Đồng.

Nguồn: NB06, bảng "Từ vấn đề đến quyết định".
**Cắt bù:** ở mục 1, câu liệt kê các nguồn ("nơi tổng hợp dữ liệu từ giacaphe.com, webgia.com, …, openweathermap.org") trùng với mục 2.1, có thể rút còn "qua API của dulieu.dev [2]".

## 8. Tài liệu tham khảo

**Thêm:**
> [3] R. J. Hyndman, G. Athanasopoulos, *Forecasting: Principles and Practice*, 3rd ed., OTexts, 2021.
> [4] Slide môn DS111 – Phân tích dữ liệu, Bài 02: Tiền xử lý dữ liệu. [NHÓM ĐIỀN: tên giảng viên, trường, năm]
> [5] L. Breiman, "Random Forests", *Machine Learning*, vol. 45, pp. 5–32, 2001.

Trích [5] ở mục 3.3, sau chữ "Random Forest" lần đầu xuất hiện. Phần tài liệu tham khảo nằm ngoài 10 trang nội dung.

## 9. Việc nhóm cần kiểm tra sau khi sửa

- Xuất lại báo cáo và đếm trang: phần nội dung không quá 10 trang.
- Nếu thay Hình 3 hoặc thêm hình, lấy ảnh từ notebook đã chạy (NB03 mục 1.4–1.6).
- Câu mục 7.1 về mô hình dữ liệu phải đúng với file Power BI thật.
