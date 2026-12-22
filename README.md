
# DS111 – Phân tích Dữ liệu (Data Analytics)

Dự án học tập môn **DS111 – Phân tích Dữ liệu**

## 1. Giới thiệu dự án

**Đề tài:** Phân tích và dự đoán giá cà phê nội địa Tây Nguyên theo ngày dựa trên Random Forest và Linear Regression (Nhóm 8).

**Loại bài toán: Regression – hồi quy.** Biến mục tiêu là giá cà phê (VND/kg), một số liên tục.

**Mục tiêu:** tìm các yếu tố liên quan đến giá cà phê nội địa tại 4 tỉnh Tây Nguyên (Gia Lai, Lâm Đồng, Đắk Lắk, Đắk Nông),
rồi dự đoán giá từng tỉnh cho phiên kế tiếp và so sánh với cách lấy giá phiên trước làm dự báo.

**Báo cáo:** file báo cáo (Nhom08_Bao_cao, bản 2 ngày 18/12/2026) lưu ngoài repo. Trong notebook, cell tạo ra mỗi hình
và bảng có ghi "Bảng X / Hình X trong báo cáo" (xem mục 8). Đề xuất sửa báo cáo theo yêu cầu giảng viên: `docs/DE_XUAT_SUA_BAO_CAO.md`.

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
- **Trực quan hóa:** Matplotlib (`Series.plot()`, `DataFrame.plot()`, pyplot)
- **Workbook:** openpyxl
- **Dashboard:** Power BI (nhóm dựng từ 2 file CSV, xem mục 6)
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

**File:** `data/processed/coffee_abt.csv`, tạo bởi `notebook/04_data_preparation.ipynb` theo 5 bước: Khuyết → Định dạng → Đặc trưng → Mã hóa → Loại bỏ.

- **Số bản ghi:** 616 (154 phiên × 4 tỉnh)
- **Số cột:** 21
- **Thời gian:** 28/05/2026 – 06/11/2026
- **Đơn vị quan sát:** một tỉnh tại một phiên (ngày có ghi nhận)
- **Biến mục tiêu:** `coffee_price_vnd_kg`; biến mục tiêu phụ: `target_price_change`
- **Giá trị khuyết sau xử lý:** 0

Mọi đặc trưng chỉ lấy từ các phiên **trước** phiên cần dự đoán (hậu tố `_lag1`, `_prev`), trừ `region` và `day_of_week`. Dữ liệu được lưu ở dạng chưa chuẩn hóa.
Ý nghĩa 21 cột nằm trong `configs/tu_dien_du_lieu.json` (sheet `TuDienDuLieu` của workbook).

**Cột `split`** chia dữ liệu theo thời gian:

| `split` | Khoảng ngày | Số dòng |
|---|---|---|
| `train` | 28/05/2026 – 21/09/2026 | 432 |
| `test` | 22/09/2026 – 06/11/2026 | 184 |

**Tập kiểm định (chỉ dùng trong NB05):** tập huấn luyện được chia tiếp theo thời gian. 86 phiên đầu (344 dòng, 28/05–22/08)
dùng để học, 22 phiên cuối (88 dòng, 23/08–21/09) làm tập kiểm định để chọn mô hình và tham số. Sau khi chọn xong, mô hình
được huấn luyện lại trên đủ 432 dòng. Tập kiểm thử (184 dòng) chỉ dùng một lần ở NB06.

### Các file cấu hình

| File | Nội dung |
|---|---|
| `configs/paths.json` | Mọi đường dẫn của dự án |
| `configs/features.json` | Biến mục tiêu, 16 đặc trưng theo loại, nhóm thời tiết, ngày chia tập, các cột đã loại kèm lý do (NB04 tạo) |
| `configs/best_config.json` | Cấu hình đã chọn của từng mô hình: loại bài toán, biến mục tiêu, đặc trưng, tham số, MSE/RMSE/R² kiểm định, mô hình chính (NB05 tạo, NB06 đọc) |
| `configs/tu_dien_du_lieu.json` | Ý nghĩa các cột của bảng tích hợp (Bảng 1) và của ABT |

## 5. Cấu trúc và luồng dữ liệu

```
src/config.py     đường dẫn, hằng số, đọc features.json, vn_num(), fmt_p()
src/prepare.py    các hàm của 5 bước xử lý và hàm tạo đặc trưng (NB04, NB06 dùng chung)
src/model.py      bộ tiền xử lý, pipeline, dự đoán giá, thang đo, lưu/đọc best_config.json
src/plots.py      các hàm vẽ dùng chung (định dạng trục, ghi giá trị lên cột)
src/workbook.py   tạo workbook/DS111_Nhom08_Workbook.xlsx
notebook/01…06    gọi hàm, hiện kết quả, nhận xét
```

| Notebook | Đầu vào | Đầu ra |
|---|---|---|
| `01_data_collection` | API dulieu.dev (cần API key) | `data/raw/*.csv`, `data/raw/*_progress.json` |
| `02_data_integration` | 5 file trong `data/raw/` | `data/processed/coffee_analytics.csv` (644 × 12) |
| `03_data_exploration` | `coffee_analytics.csv`, file giá cà phê thô | Không ghi file, chỉ phân tích (EDA) |
| `04_data_preparation` | `coffee_analytics.csv`, file thời tiết thô | `coffee_abt.csv` (616 × 21), `configs/features.json`, `models/preprocessor_lr.joblib`, `models/preprocessor_rf.joblib` |
| `05_modeling` | ABT, `features.json`, 2 bộ tiền xử lý | `models/linear_regression.joblib`, `models/random_forest.joblib`, `models/validation_results.csv`, `configs/best_config.json` |
| `06_evaluation` | ABT, 2 mô hình, `best_config.json`, `coffee_analytics.csv` | `models/test_results.csv`, `dashboard/dashboard_gia_ca_phe.csv`, `dashboard/du_bao_ngay_tiep_theo.csv` |
| `src/workbook.py` | Các file trên | `workbook/DS111_Nhom08_Workbook.xlsx` |

> **Không chạy lại NB01.** Notebook này cần API key và sẽ ghi đè dữ liệu thô trong `data/raw/`. Dữ liệu thô hiện có là bản chính thức.

## 6. Cài đặt và xuất dữ liệu cho Power BI

### Cài đặt và chạy

Chạy trong thư mục gốc của repo (Windows, Python 3.13):

```bash
py -3.13 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cd notebook
jupyter nbconvert --to notebook --execute --inplace 02_data_integration.ipynb 03_data_exploration.ipynb 04_data_preparation.ipynb 05_modeling.ipynb 06_evaluation.ipynb
cd ..
python -m src.workbook
```

Các notebook phải chạy **theo đúng thứ tự 02 → 06**, vì notebook sau đọc file do notebook trước tạo ra. Lệnh cuối tạo workbook từ các file vừa xuất.

### Hai file cho Power BI (trong `dashboard/`, do mục 6.7 của NB06 xuất)

**`dashboard_gia_ca_phe.csv`** – 616 dòng × 15 cột, mỗi dòng là một tỉnh tại một phiên (28/05–06/11/2026):

| Cột | Ý nghĩa |
|---|---|
| `ngay` | Ngày của phiên |
| `tinh` | Tỉnh: Gia Lai, Lâm Đồng, Đắk Lắk, Đắk Nông |
| `tuan` | Ngày Thứ Hai đầu tuần của phiên |
| `giai_doan` | `Huấn luyện` (đến 21/09) hoặc `Kiểm thử` (từ 22/09) |
| `gia_that` | Giá thật (VND/kg) |
| `gia_du_doan_rf` | Giá dự đoán của Random Forest = thay đổi giá dự đoán + giá phiên trước |
| `gia_phien_truoc` | Giá phiên trước, là dự báo tham chiếu |
| `sai_so_rf` | `gia_du_doan_rf − gia_that` |
| `sai_so_phien_truoc` | `gia_phien_truoc − gia_that` |
| `usd_buy_vnd`, `usd_sell_vnd`, `usd_transfer_vnd` | Tỷ giá USD mua vào, bán ra, chuyển khoản của Vietcombank (VND) trong chính phiên đó |
| `diesel_price` | Giá dầu diesel trong chính phiên đó |
| `robusta_price_usd_tonne` | Giá Robusta (USD/tấn) trong chính phiên đó |
| `brent_price_usd_barrel` | Giá dầu Brent (USD/thùng) trong chính phiên đó |

6 cột thị trường chỉ để hiển thị, không phải đầu vào của mô hình. Ngày nguồn không có dữ liệu thì ô để trống (không phải 0).
**RMSE và tỷ lệ đoán đúng chiều chỉ tính trên `giai_doan = "Kiểm thử"`**: Random Forest đã học các dòng Huấn luyện.

**`du_bao_ngay_tiep_theo.csv`** – 4 dòng × 5 cột: `Ngày dự báo` (07/11/2026), `Tỉnh`, `Giá 06/11`, `Giá dự báo 07/11`, `Chênh lệch` (dự báo − giá 06/11, VND/kg).
Dự báo từ Random Forest huấn luyện lại trên đủ 616 dòng với tham số trong `configs/best_config.json`; mô hình này không được lưu.

## 7. Tái lập kết quả

- Chia dữ liệu theo thời gian, không xáo trộn ngẫu nhiên.
- `SEED = 42` cho Random Forest. Phép thử cách điền khuyết ở NB03 cũng cố định seed 42.
- Random Forest dùng `n_jobs = 1` để phép cộng dự đoán của các cây theo thứ tự cố định.
- Phiên bản thư viện ghi trong `requirements.txt`.
- Chạy lại NB02 → NB06 cho ra cùng file `data/processed/*.csv` (giống từng byte, đã kiểm tra md5) và cùng các CSV kết quả trong `models/` và `dashboard/`.
  File mô hình `.joblib` không nên so bằng md5: chạy trên máy khác, số thực có thể lệch cỡ 1e-8 và file khác byte dù kết quả như nhau.

## 8. Tra cứu: hình và bảng trong báo cáo

Trong notebook, tìm theo chữ "Bảng X trong báo cáo" hoặc "Hình X trong báo cáo".

| Báo cáo | Nội dung | Notebook | Mục trong notebook |
|---|---|---|---|
| Hình 1 | Quy trình thu thập và xây dựng bộ dữ liệu | Sơ đồ, không có code (`so_do_rut_gon.png`, ngoài repo); ghi nguồn ở đầu `02_data_integration` | — |
| Bảng 1 | Mô tả các biến | `03_data_exploration` | Mục 1.2. Thống kê mô tả |
| Bảng 2 | Giá trị thiếu theo cột | `03_data_exploration` | Mục 2.1. Dữ liệu thiếu, a) |
| Hình 2 | Quy trình CRISP-DM | Sơ đồ, không có code (`so_do_phuong_phap.png`, ngoài repo); ghi nguồn ở đầu `03_data_exploration` | — |
| Hình 3 | Giá 4 tỉnh và chênh lệch so với trung bình cùng ngày | `03_data_exploration` | Mục 1.4 |
| — | ANOVA theo tỉnh, tự tương quan (báo cáo mục 4.1) | `03_data_exploration` | Mục 1.8 |
| Bảng 3 | Tương quan với giá trung bình 4 tỉnh | `03_data_exploration` | Cuối mục 1.8 |
| Hình 4 | Vị trí giá trị thiếu theo ngày | `03_data_exploration` | Mục 2.1, a) |
| — | MAE của 3 cách điền Robusta (báo cáo mục 4.3) | `03_data_exploration` | Mục 2.1, d) |
| Bảng 4 | Kết quả tốt nhất trên tập kiểm định | `05_modeling` | Mục 5.3 |
| Hình 5 | Hệ số Linear Regression và độ quan trọng Random Forest | `05_modeling` | Mục 5.5, "Đặc trưng nào ảnh hưởng nhiều nhất?" |
| Bảng 5 | Kết quả trên tập kiểm thử | `06_evaluation` | Cuối mục 6.5 |
| Hình 6 | Giá thực tế, giá dự đoán và sai số | `06_evaluation` | Mục 6.3 |
| Bảng 6 | RMSE theo giai đoạn và theo khoảng giá | `06_evaluation` | Cuối mục 6.4 |

Phần bổ sung theo yêu cầu giảng viên (chưa có trong báo cáo bản 2):

| Nội dung | Notebook | Mục |
|---|---|---|
| Giá trung bình tháng nhóm theo quý; chênh lệch theo tỉnh (biểu đồ cột) | `03_data_exploration` | Mục 1.5, 1.6 |
| Hai kết quả thăm dò có giá trị nhất | `03_data_exploration` | Cuối notebook |
| 5 bước xử lý; bảng cơ sở của từng đặc trưng | `04_data_preparation` | Bước 1–5; "Cơ sở của từng đặc trưng" (cuối Bước 3) |
| So sánh One-Hot và Label Encoding | `05_modeling` | Sau mục 5.4 |
| Xuất dữ liệu cho Power BI; bảng từ vấn đề đến quyết định | `06_evaluation` | Mục 6.7; cuối notebook |
| Workbook kế hoạch và dữ liệu | `workbook/DS111_Nhom08_Workbook.xlsx` | 9 sheet |

## 9. Số dòng code

Đếm dòng không trống và không phải dòng chỉ có chú thích, gồm cell code của notebook và mọi file `.py`.

| File | Trước khi rút gọn | Hiện tại |
|---|---|---|
| `01_data_collection` (không sửa) | 252 | 252 |
| `02_data_integration` | 72 | 68 |
| `03_data_exploration` | 629 | 267 |
| `04_data_preparation` | 386 | 239 |
| `05_modeling` | 178 | 176 |
| `06_evaluation` | 144 | 178 |
| `07_deployment` (đã bỏ, phần cần giữ chuyển vào NB06) | 216 | 0 |
| `src/` (config, prepare, model, plots) | 0 | 210 |
| `src/workbook.py` | 0 | 82 |
| **Tổng** | **1.877** | **1.472** |

---

**Môn học:** DS111 – Phân tích Dữ liệu  
**Mục đích:** Học tập và thực hành phân tích dữ liệu bằng Python.
