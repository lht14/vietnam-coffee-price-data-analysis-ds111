# YÊU CẦU CỦA GIẢNG VIÊN – ĐỒ ÁN DS111 (NHÓM 8)

Biên tập từ file NOTE của nhóm (gồm cả các tab con "27/11", "Kiểm tra" và 2 ảnh slide), sắp theo việc phải làm và đối chiếu với repo ở commit `1264286`.
Các mục không áp dụng cho đồ án này (mini seminar, bài tập 13/11 về SIZE/FLOOR, nguồn UCI/Kaggle) đã được lược bớt.

Trạng thái: ✅ đạt · 🟡 đạt một phần · ❌ chưa đạt · 👤 người trong nhóm phải tự làm

## A. Tổng quan

| Mã | Yêu cầu | Hiện trạng | |
|---|---|---|---|
| A1 | Dữ liệu có cấu trúc, tự thu thập, 200–500 dòng là được, trên 10 thuộc tính (cố gắng 15) | 644 dòng × 12 cột tự thu thập; sau xử lý 616 × 21 | ✅ |
| A2 | Theo CRISP-DM và có kịch bản: xác định vấn đề → thu thập → phân tích → trực quan → ra quyết định | Có CRISP-DM; bước "ra quyết định" còn mờ, chỉ nằm trong `insights.csv` | 🟡 |
| A3 | Đồ án dưới 1.000 dòng code | **1.877 dòng** (không tính dòng trống và dòng chỉ có chú thích). NB03 chiếm 629 | ❌ |
| A4 | Triển khai theo dạng module (điểm cộng) | Chưa có file `.py`; cùng một đoạn đọc đường dẫn và hàm `vn_num` bị chép lại ở nhiều notebook | ❌ |
| A5 | Code bám sát báo cáo | Hình và bảng đã ghi nguồn; nhưng nhiều phân tích trong NB03 không có trong báo cáo | 🟡 |
| A6 | Có workbook thể hiện kế hoạch từ dữ liệu thô đến hoàn chỉnh, kèm readme và các sheet | Có README, chưa có workbook | ❌ |
| A7 | Không làm đẹp dữ liệu; báo cáo đúng kết quả hiện có | Giữ ngoại lệ, báo cáo cả kết quả không tốt | ✅ |
| A8 | Nộp 3 sản phẩm: slide, file code, báo cáo (tối đa 10 trang Word) | Cần tự kiểm tra số trang và slide | 👤 |
| A9 | Tên đề tài = động từ + cơ sở (thuật toán/công cụ) + chủ đề | "Phân tích và dự đoán … dựa trên Random Forest và Linear Regression" | ✅ |

## B. Xử lý dữ liệu

| Mã | Yêu cầu | Hiện trạng | |
|---|---|---|---|
| B1 | Đi đúng 5 bước: (1) Khuyết: đưa về giá trị chuẩn rồi loại bỏ hoặc thay thế; (2) Định dạng, không format được thì thành NaN; (3) Đặc trưng: tạo hoặc biến đổi; (4) Mã hóa; (5) Loại bỏ | NB04 làm đủ việc nhưng đánh số 3.1–3.8 theo thứ tự khác; bước 2 chưa dùng `errors="coerce"` | 🟡 |
| B2 | Mỗi đặc trưng tạo/biến đổi phải có cơ sở trích dẫn, không nói "dùng kinh nghiệm" | Báo cáo chỉ có 2 tài liệu tham khảo; NB04 có chỗ ghi "hiểu biết domain" mà không trích dẫn | ❌ |
| B3 | Mã hóa phải ghi cơ sở, hiểu domain | Đang dùng One-Hot, chưa giải thích vì sao không dùng Label Encoding | 🟡 |

**B3 có hai ý khác nhau trong note:** một chỗ ghi "hiệu quả nhất vẫn là label encoding", còn bài ngày 13/11 dùng One-Hot của sklearn trong pipeline cho biến khu vực.
Hướng xử lý: giữ One-Hot vì `region` không có thứ tự (slide Bài 02), và thêm bảng so sánh hai cách trên tập kiểm định để có số liệu trả lời.

## C. Phân tích thăm dò

| Mã | Yêu cầu | Hiện trạng | |
|---|---|---|---|
| C1 | Nêu được **một** kết quả thăm dò có giá trị nhất, và thêm một kết quả nữa | Có nhiều kết quả, chưa xếp hạng | ❌ |
| C2 | Kết quả nên là điều trái với quy luật thông thường; không chỉ tả "x, y biến đổi" | Có sẵn bằng chứng nhưng chưa làm nổi bật | 🟡 |
| C3 | Phân biệt Pearson (mặc định của `df.corr()`), Spearman, Kendall | Có đủ cả 3 trong NB03 | ✅ |
| C4 | Phân tích kỹ rồi mới chọn thuật toán | Có | ✅ |

**Đề xuất 2 kết quả để trả lời giảng viên:**

1. **Giá bốn tỉnh trông như không khác nhau, nhưng thực ra có thứ bậc cố định.** ANOVA trên giá gốc cho p = 0,442. Khi trừ giá trung bình cùng ngày, yếu tố tỉnh giải thích khoảng 94% phần chênh lệch (η² = 0,94). Lâm Đồng thấp nhất ở **161/161 ngày**, Đắk Nông cao nhất hoặc đồng hạng cao nhất ở **161/161 ngày**; hai tỉnh cách nhau trung bình 672 VND/kg. *Quyết định:* khi thu mua liên tỉnh, so chi phí vận chuyển với mức chênh này.
2. **Độ ẩm có vẻ liên quan đến giá, nhưng quan hệ đó biến mất khi xét thay đổi theo ngày.** r giảm từ 0,51 xuống 0,02 (p = 0,840), trong khi Robusta vẫn còn 0,50 (từ 0,83). *Quyết định:* theo dõi Robusta, không dựa vào thời tiết hằng ngày.

## D. Trực quan và dashboard

| Mã | Yêu cầu | Hiện trạng | |
|---|---|---|---|
| D1 | Dashboard phải có lý do, mục tiêu, triết lý xây dựng | Báo cáo mục 7.1 chỉ có 2 câu, chưa nêu | ❌ |
| D2 | Dùng Power BI, thể hiện 4 chức năng: kết nối, biến đổi, mô hình hóa, trực quan dữ liệu | Repo không có file `.pbix`, báo cáo không có ảnh dashboard | 👤 |
| D3 | Nhiều nguồn thì phải mô hình hóa dữ liệu | Có 5 nhóm nguồn nhưng xuất 1 bảng phẳng, chưa có bảng fact/dim | ❌ |
| D4 | Vẽ bằng `Series.plot()` / `DataFrame.plot()` hoặc pyplot; tách `df_nhỏ` trước, không vẽ thẳng từ `df_all` | Nhiều biểu đồ dùng seaborn trên `df` gốc | ❌ |
| D5 | So sánh thì dùng biểu đồ cột | So sánh tỉnh, tháng đang dùng boxplot/violin; RMSE đã dùng cột | 🟡 |
| D6 | Nhóm cột hợp lý, ví dụ theo quý thay vì vẽ liền 12 tháng | Chưa nhóm. Dữ liệu chỉ có tháng 5–11, nên có 3 nhóm: Quý 2 (T5–6), Quý 3 (T7–9), Quý 4 (T10–11) | ❌ |

## E. Mô hình và dự đoán

| Mã | Yêu cầu | Hiện trạng | |
|---|---|---|---|
| E1 | Bài toán hồi quy phải gắn nhãn "Regression" | Báo cáo ghi "hồi quy", chưa ghi Regression | 🟡 |
| E2 | Thử nhiều mô hình, có một mô hình truyền thống, hiểu thang đo | Linear Regression và Random Forest; MSE, RMSE, R² | ✅ |
| E3 | Có cấu trúc dữ liệu lưu các cấu hình tìm được ("10 điểm very good") | Có `validation_results.csv` (132 dòng), nhưng cấu hình được chọn chỉ nằm trong `.joblib` và bị viết cứng ở NB07 | 🟡 |
| E4 | Không thay đổi dữ liệu để dự đoán tốt hơn | Đúng | ✅ |

## F. Chuẩn bị vấn đáp (👤)

- Ai làm phần nào thì giảng viên hỏi người đó, nên mỗi người phải giải thích được code phần mình sau khi sửa.
- Câu gần như chắc chắn được hỏi: *"Trình bày một kết quả thăm dò hữu ích nhất? Còn kết quả nào nữa không?"* → mục C.
