
# DS111 – Phân tích Dữ liệu (Data Analytics)

Dự án học tập môn **DS111 – Phân tích Dữ liệu**

## 1. Giới thiệu dự án

**Đề tài:** Phân tích và dự đoán giá cà phê nội địa Tây Nguyên theo ngày dựa trên Random Forest và Linear Regression (Nhóm 8).

**Mục tiêu:** tìm các yếu tố liên quan đến giá cà phê nội địa tại 4 tỉnh Tây Nguyên (Gia Lai, Lâm Đồng, Đắk Lắk, Đắk Nông),
rồi dự đoán giá từng tỉnh cho phiên kế tiếp và so sánh với cách lấy giá phiên trước làm dự báo.

**Báo cáo:** file báo cáo (Nhom08_Bao_cao, bản 2 ngày 18/12/2026) lưu ngoài repo. Trong notebook, cell tạo ra mỗi hình
và bảng có ghi "Bảng X / Hình X trong báo cáo" (xem mục 8).

Quy trình phân tích dựa trên **CRISP-DM** gồm 6 giai đoạn: Business Understanding, Data Understanding, Data Preparation, Modeling, Evaluation và Deployment.

## 2. Nội dung chương trình

| Chương | Nội dung |
|---|---|
| 1 | Giới thiệu và thu thập dữ liệu |
| 2 | Xử lý dữ liệu (Data Preprocessing) |
| 3 | Phân tích và xây dựng Dashboard |
| 4 | Phân tích thăm dò dữ liệu (EDA) |
| 5 | Phân tích dự đoán (Predictive Analytics) |
| 6 | Phân tích chẩn đoán |
| 7 | Xây dựng quy trình phân tích dữ liệu |

## 3. Công nghệ sử dụng

- **Ngôn ngữ:** Python 3.13 (phiên bản thư viện trong `requirements.txt`)
- **Xử lý dữ liệu:** Pandas, NumPy
- **Thống kê:** SciPy
- **Học máy:** Scikit-learn
- **Trực quan hóa:** Matplotlib, Seaborn
- **Dashboard:** Power BI
- **Môi trường:** Jupyter Notebook, VS Code

## 4. Bộ dữ liệu

Dữ liệu thô gồm 6 file CSV trong `data/raw/`, thuộc 5 nhóm. Nhóm hàng hóa có 2 file: bản lấy từ API (`commodities_api_raw_v2.csv`)
và bản đã chọn mặt hàng (`commodities_history_v2.csv`); NB02 dùng bản đã chọn.

| Nhóm dữ liệu | Mục đích |
|---|---|
| Nông sản | Phân tích giá cà phê nội địa |
| Thời tiết | Nhiệt độ, độ ẩm và điều kiện thời tiết |
| Tỷ giá | Tỷ giá USD/VND |
| Nhiên liệu | Giá dầu diesel |
| Hàng hóa thế giới | Giá cà phê Robusta và dầu Brent |

### Dataset sau tiền xử lý (ABT)

**File:** `data/processed/coffee_abt.csv`, tạo bởi `notebook/04_data_preparation.ipynb`

- **Số bản ghi:** 616 (154 phiên × 4 tỉnh)
- **Số cột:** 21
- **Thời gian:** 28/05/2026 – 06/11/2026
- **Địa phương:** Gia Lai, Lâm Đồng, Đắk Lắk, Đắk Nông
- **Đơn vị quan sát:** một tỉnh tại một phiên (ngày có ghi nhận)
- **Biến mục tiêu:** `coffee_price_vnd_kg`; biến mục tiêu phụ: `target_price_change`
- **Giá trị khuyết sau xử lý:** 0

Mọi đặc trưng chỉ lấy từ các phiên **trước** phiên cần dự đoán (hậu tố `_lag1`, `_prev`), trừ `region` và `day_of_week`. Dữ liệu được lưu ở dạng chưa chuẩn hóa.

**Cột `split`** chia dữ liệu theo thời gian:

| `split` | Khoảng ngày | Số dòng |
|---|---|---|
| `train` | 28/05/2026 – 21/09/2026 | 432 |
| `test` | 22/09/2026 – 06/11/2026 | 184 |

**Tập kiểm định (chỉ dùng trong NB05):** tập huấn luyện được chia tiếp theo thời gian. 86 phiên đầu (344 dòng, 28/05–22/08)
dùng để học, 22 phiên cuối (88 dòng, 23/08–21/09) làm tập kiểm định để chọn mô hình và tham số. Sau khi chọn xong, mô hình
được huấn luyện lại trên đủ 432 dòng. Tập kiểm thử (184 dòng) chỉ dùng một lần ở NB06.

### Danh sách 21 cột

| Cột | Ý nghĩa |
|---|---|
| date | Ngày của phiên |
| region | Địa phương (khóa, đồng thời là đặc trưng) |
| split | Tập dữ liệu: `train` hoặc `test` |
| month | Tháng, chỉ dùng để mô tả, không phải đặc trưng |
| coffee_price_vnd_kg | Giá cà phê nội địa (VND/kg), biến mục tiêu |
| target_price_change | Giá phiên này − giá phiên trước (VND/kg), biến mục tiêu phụ |
| price_lag1 | Giá phiên trước |
| price_ma7_prev | Trung bình giá 7 phiên trước |
| price_change_lag1 | Thay đổi giá của phiên trước |
| robusta_change_lag1 | Thay đổi giá Robusta của phiên trước (VND/kg) |
| robusta_vnd_kg_lag1 | Giá Robusta phiên trước, quy đổi ra VND/kg |
| usd_transfer_lag1 | Tỷ giá USD chuyển khoản phiên trước |
| diesel_lag1 | Giá dầu diesel phiên trước |
| brent_lag1 | Giá dầu Brent phiên trước |
| market_missing_lag1 | Cờ: phiên trước thiếu ít nhất một giá thị trường (đã điền) |
| robusta_missing_lag1 | Cờ: phiên trước thiếu giá Robusta (đã điền) |
| temperature_lag1 | Nhiệt độ phiên trước |
| humidity_lag1 | Độ ẩm phiên trước |
| weather_group_lag1 | Nhóm thời tiết phiên trước: mưa, không mưa |
| weather_fetched_0h_lag1 | Cờ: dữ liệu thời tiết phiên trước được lấy lúc 0h |
| day_of_week | Thứ trong tuần (0 = Thứ Hai) |

### Các file đi kèm ABT

| File | Nội dung |
|---|---|
| `configs/features.json` | Tên biến mục tiêu, danh sách 16 đặc trưng theo loại, nhóm đặc trưng thời tiết, ngày chia tập, các cột đã loại kèm lý do |
| `models/preprocessor_lr.joblib` | Bộ tiền xử lý cho Linear Regression (one-hot và chuẩn hóa), chưa `fit` |
| `models/preprocessor_rf.joblib` | Bộ tiền xử lý cho Random Forest (one-hot, không chuẩn hóa), chưa `fit` |

Hai bộ tiền xử lý được đặt trong `Pipeline` và chỉ `fit` trên dữ liệu huấn luyện. Mọi đường dẫn khai báo trong `configs/paths.json`.

## 5. Luồng dữ liệu

| Notebook | Đầu vào | Đầu ra |
|---|---|---|
| `01_data_collection` | API dulieu.dev (cần API key) | `data/raw/*.csv`, `data/raw/*_progress.json` |
| `02_data_integration` | 5 file trong `data/raw/` | `data/processed/coffee_analytics.csv` (644 × 12) |
| `03_data_exploration` | `coffee_analytics.csv`, một số file thô | Không ghi file, chỉ phân tích (EDA) |
| `04_data_preparation` | `coffee_analytics.csv`, file thời tiết thô | `data/processed/coffee_abt.csv` (616 × 21), `configs/features.json`, `models/preprocessor_lr.joblib`, `models/preprocessor_rf.joblib` |
| `05_modeling` | ABT, `features.json`, 2 bộ tiền xử lý | `models/linear_regression.joblib`, `models/random_forest.joblib`, `models/validation_results.csv` |
| `06_evaluation` | ABT, 2 mô hình | `models/test_results.csv` |
| `07_deployment` | `coffee_analytics.csv`, ABT, `random_forest.joblib`, `test_results.csv` | `dashboard/*.csv`, `dashboard/dashboard_mau.png`, `models/random_forest_full.joblib` |

> **Không chạy lại NB01.** Notebook này cần API key và sẽ ghi đè dữ liệu thô trong `data/raw/`. Dữ liệu thô hiện có là bản chính thức.

## 6. Cài đặt và chạy

```bash
python -m venv .venv                 # Python 3.13
.venv\Scripts\activate               # Windows
pip install -r requirements.txt
cd notebook
jupyter nbconvert --to notebook --execute --inplace 02_data_integration.ipynb 03_data_exploration.ipynb 04_data_preparation.ipynb 05_modeling.ipynb 06_evaluation.ipynb 07_deployment.ipynb
```

Các notebook phải chạy **theo đúng thứ tự 02 → 07**, vì notebook sau đọc file do notebook trước tạo ra. Cách đã kiểm chứng:
vào thư mục `notebook/` rồi chạy `nbconvert` như trên.

## 7. Tái lập kết quả

- Chia dữ liệu theo thời gian, không xáo trộn ngẫu nhiên.
- `SEED = 42` cho Random Forest. Các bước có yếu tố ngẫu nhiên ở NB03 và NB04 (che dữ liệu để thử cách điền khuyết, lấy mẫu, `regplot`) cũng cố định seed 42.
- Random Forest dùng `n_jobs = 1` để phép cộng dự đoán của các cây theo thứ tự cố định, kết quả tái lập được từng chữ số.
- Phiên bản thư viện ghi trong `requirements.txt`.
- Chạy lại NB02 → NB07 cho ra cùng file dữ liệu và mô hình (đã kiểm tra md5).

## 8. Tra cứu: hình và bảng trong báo cáo

Trong notebook, tìm theo chữ "Bảng X trong báo cáo" hoặc "Hình X trong báo cáo".

| Báo cáo | Nội dung | Notebook | Mục trong notebook |
|---|---|---|---|
| Hình 1 | Quy trình thu thập và xây dựng bộ dữ liệu | Sơ đồ, không có code (`so_do_rut_gon.png`, ngoài repo); ghi nguồn ở đầu `02_data_integration` | — |
| Bảng 1 | Mô tả các biến | `03_data_exploration` | Mục 1.2. Thống kê mô tả |
| Bảng 2 | Giá trị thiếu theo cột | `03_data_exploration` | Mục 2.1. Dữ liệu thiếu, a) |
| Hình 2 | Quy trình CRISP-DM | Sơ đồ, không có code (`so_do_phuong_phap.png`, ngoài repo); ghi nguồn ở đầu `03_data_exploration` | — |
| Hình 3 | Giá 4 tỉnh và chênh lệch so với trung bình cùng ngày | `03_data_exploration` | Mục 1.4. Giá cà phê theo thời gian và theo tỉnh |
| — | ANOVA theo tỉnh (báo cáo mục 4.1) | `03_data_exploration` | Mục 1.8. So sánh nhóm (ANOVA) |
| Bảng 3 | Tương quan với giá trung bình 4 tỉnh | `03_data_exploration` | Cuối mục 1.8 |
| Hình 4 | Vị trí giá trị thiếu theo ngày | `03_data_exploration` | Mục 2.1. Dữ liệu thiếu, a) |
| Bảng 4 | Kết quả tốt nhất trên tập kiểm định | `05_modeling` | Mục 5.3. Chạy các cấu hình trên tập kiểm định |
| Hình 5 | Hệ số Linear Regression và độ quan trọng Random Forest | `05_modeling` | Mục 5.5, "Đặc trưng nào ảnh hưởng nhiều nhất?" |
| Hình 6 | Giá thực tế, giá dự đoán và sai số | `06_evaluation` | Mục 6.3. Giá thật và giá dự đoán theo thời gian |
| Bảng 6 | RMSE theo giai đoạn và theo khoảng giá | `06_evaluation` | Cuối mục 6.4 |
| Bảng 5 | Kết quả trên tập kiểm thử | `06_evaluation` | Cuối mục 6.5 |

---

**Môn học:** DS111 – Phân tích Dữ liệu  
**Mục đích:** Học tập và thực hành phân tích dữ liệu bằng Python.