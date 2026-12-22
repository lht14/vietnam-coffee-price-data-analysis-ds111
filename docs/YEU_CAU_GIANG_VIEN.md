# YÊU CẦU CỦA GIẢNG VIÊN – ĐỒ ÁN DS111 (NHÓM 8)

Biên tập từ file NOTE của nhóm (gồm cả các tab con "27/11", "Kiểm tra" và 2 ảnh slide), sắp theo việc phải làm và đối chiếu với repo ở commit `1264286`. Cột trạng thái cập nhật sau khi chỉnh code trên nhánh `chinh-theo-yeu-cau-gv` (22/12/2026).
Các mục không áp dụng cho đồ án này (mini seminar, bài tập 13/11 về SIZE/FLOOR, nguồn UCI/Kaggle) đã được lược bớt.

Trạng thái: ✅ đạt · 🟡 đạt một phần · ❌ chưa đạt · 👤 người trong nhóm phải tự làm

## A. Tổng quan

| Mã | Yêu cầu | Hiện trạng | |
|---|---|---|---|
| A1 | Dữ liệu có cấu trúc, tự thu thập, 200–500 dòng là được, trên 10 thuộc tính (cố gắng 15) | 644 dòng × 12 cột tự thu thập; sau xử lý 616 × 21 | ✅ |
| A2 | Theo CRISP-DM và có kịch bản: xác định vấn đề → thu thập → phân tích → trực quan → ra quyết định | Bảng "Từ vấn đề đến quyết định" ở cuối NB06, có 4 quyết định cụ thể | ✅ |
| A3 | Đồ án dưới 1.000 dòng code | Từ 1.877 xuống **1.472 dòng** (1.220 nếu không tính NB01). Chưa đạt; xem README mục 9 | ❌ |
| A4 | Triển khai theo dạng module (điểm cộng) | `src/config.py`, `prepare.py`, `model.py`, `plots.py`, `workbook.py`; đường dẫn, `vn_num` và phép tạo đặc trưng chỉ còn một nơi | ✅ |
| A5 | Code bám sát báo cáo | Đã bỏ các phân tích NB03 không có trong báo cáo; phần bổ sung mới cần đưa vào báo cáo theo `docs/DE_XUAT_SUA_BAO_CAO.md` | 🟡 |
| A6 | Có workbook thể hiện kế hoạch từ dữ liệu thô đến hoàn chỉnh, kèm readme và các sheet | `workbook/DS111_Nhom08_Workbook.xlsx`, 9 sheet, tạo bằng `python -m src.workbook`; ngày tháng và người làm NB04 còn `[NHÓM ĐIỀN]` | ✅ |
| A7 | Không làm đẹp dữ liệu; báo cáo đúng kết quả hiện có | Giữ ngoại lệ, báo cáo cả kết quả không tốt | ✅ |
| A8 | Nộp 3 sản phẩm: slide, file code, báo cáo (tối đa 10 trang Word) | Cần tự kiểm tra số trang và slide | 👤 |
| A9 | Tên đề tài = động từ + cơ sở (thuật toán/công cụ) + chủ đề | "Phân tích và dự đoán … dựa trên Random Forest và Linear Regression" | ✅ |

## B. Xử lý dữ liệu

| Mã | Yêu cầu | Hiện trạng | |
|---|---|---|---|
| B1 | Đi đúng 5 bước: (1) Khuyết: đưa về giá trị chuẩn rồi loại bỏ hoặc thay thế; (2) Định dạng, không format được thì thành NaN; (3) Đặc trưng: tạo hoặc biến đổi; (4) Mã hóa; (5) Loại bỏ | NB04 sắp lại đúng 5 tiêu đề; Bước 2 dùng `errors="coerce"` và kiểm tra 0 ô thành NaN | ✅ |
| B2 | Mỗi đặc trưng tạo/biến đổi phải có cơ sở trích dẫn, không nói "dùng kinh nghiệm" | Bảng "Cơ sở của từng đặc trưng" ở NB04 (slide Bài 02, Hyndman & Athanasopoulos 2021); 5 dòng còn `[CẦN TRÍCH DẪN]` | 🟡 |
| B3 | Mã hóa phải ghi cơ sở, hiểu domain | NB04 Bước 4 ghi lý do One-Hot; NB05 so One-Hot với Label Encoding trên tập kiểm định (RF 655 / 652, LR 1.519 / 1.462) | ✅ |

**B3 có hai ý khác nhau trong note:** một chỗ ghi "hiệu quả nhất vẫn là label encoding", còn bài ngày 13/11 dùng One-Hot của sklearn trong pipeline cho biến khu vực.
Hướng xử lý: giữ One-Hot vì `region` không có thứ tự (slide Bài 02), và thêm bảng so sánh hai cách trên tập kiểm định để có số liệu trả lời.

## C. Phân tích thăm dò

| Mã | Yêu cầu | Hiện trạng | |
|---|---|---|---|
| C1 | Nêu được **một** kết quả thăm dò có giá trị nhất, và thêm một kết quả nữa | Mục "Kết quả thăm dò có giá trị nhất" cuối NB03, 2 kết quả | ✅ |
| C2 | Kết quả nên là điều trái với quy luật thông thường; không chỉ tả "x, y biến đổi" | Mỗi kết quả: điều thường nghĩ → dữ liệu cho thấy → bằng chứng tính bằng code → quyết định | ✅ |
| C3 | Phân biệt Pearson (mặc định của `df.corr()`), Spearman, Kendall | Có đủ cả 3 trong NB03 | ✅ |
| C4 | Phân tích kỹ rồi mới chọn thuật toán | Có | ✅ |

**Đề xuất 2 kết quả để trả lời giảng viên:**

1. **Giá bốn tỉnh trông như không khác nhau, nhưng thực ra có thứ bậc cố định.** ANOVA trên giá gốc cho p = 0,442. Khi trừ giá trung bình cùng ngày, yếu tố tỉnh giải thích khoảng 94% phần chênh lệch (η² = 0,94). Lâm Đồng thấp nhất ở **161/161 ngày**, Đắk Nông cao nhất hoặc đồng hạng cao nhất ở **161/161 ngày**; hai tỉnh cách nhau trung bình 672 VND/kg. *Quyết định:* khi thu mua liên tỉnh, so chi phí vận chuyển với mức chênh này.
2. **Độ ẩm có vẻ liên quan đến giá, nhưng quan hệ đó biến mất khi xét thay đổi theo ngày.** r giảm từ 0,51 xuống 0,02 (p = 0,840), trong khi Robusta vẫn còn 0,50 (từ 0,83). *Quyết định:* theo dõi Robusta, không dựa vào thời tiết hằng ngày.

## D. Trực quan và dashboard

| Mã | Yêu cầu | Hiện trạng | |
|---|---|---|---|
| D1 | Dashboard phải có lý do, mục tiêu, triết lý xây dựng | Đề xuất câu cho báo cáo mục 7.1 trong `docs/DE_XUAT_SUA_BAO_CAO.md`; dashboard do nhóm dựng | 🟡 |
| D2 | Dùng Power BI, thể hiện 4 chức năng: kết nối, biến đổi, mô hình hóa, trực quan dữ liệu | Repo không có file `.pbix`, báo cáo không có ảnh dashboard | 👤 |
| D3 | Nhiều nguồn thì phải mô hình hóa dữ liệu | Repo xuất `dashboard_gia_ca_phe.csv`; mô hình dữ liệu (bảng dim/fact, quan hệ) nhóm tự làm trong Power BI | 👤 |
| D4 | Vẽ bằng `Series.plot()` / `DataFrame.plot()` hoặc pyplot; tách `df_nhỏ` trước, không vẽ thẳng từ `df_all` | Mọi biểu đồ vẽ từ bảng nhỏ có tên (`df_gia_tinh`, `df_gia_thang`…); không còn seaborn | ✅ |
| D5 | So sánh thì dùng biểu đồ cột | Boxplot/violin đã thay bằng biểu đồ cột (NB03 mục 1.5, 1.6) | ✅ |
| D6 | Nhóm cột hợp lý, ví dụ theo quý thay vì vẽ liền 12 tháng | Giá trung bình tháng nhóm theo Quý 2, 3, 4, trục từ 0, ghi số ngày dữ liệu của từng tháng | ✅ |

## E. Mô hình và dự đoán

| Mã | Yêu cầu | Hiện trạng | |
|---|---|---|---|
| E1 | Bài toán hồi quy phải gắn nhãn "Regression" | Ghi ở đầu NB05, cuối NB06 và README; câu cho báo cáo mục 3.1 trong `DE_XUAT_SUA_BAO_CAO.md` | ✅ |
| E2 | Thử nhiều mô hình, có một mô hình truyền thống, hiểu thang đo | Linear Regression và Random Forest; MSE, RMSE, R² | ✅ |
| E3 | Có cấu trúc dữ liệu lưu các cấu hình tìm được ("10 điểm very good") | `validation_results.csv` (132 cấu hình, list[dict] → DataFrame) và `configs/best_config.json`; NB06 đọc file này, không viết cứng tham số | ✅ |
| E4 | Không thay đổi dữ liệu để dự đoán tốt hơn | Đúng | ✅ |

## F. Chuẩn bị vấn đáp (👤)

- Ai làm phần nào thì giảng viên hỏi người đó, nên mỗi người phải giải thích được code phần mình sau khi sửa.
- Câu gần như chắc chắn được hỏi: *"Trình bày một kết quả thăm dò hữu ích nhất? Còn kết quả nào nữa không?"* → mục C.
