
# DS111 – Phân tích Dữ liệu (Data Analytics)

Dự án học tập môn **DS111 – Phân tích Dữ liệu**

## 1. Giới thiệu dự án

**Đề tài:** Phân tích và dự đoán biến động giá cà phê tại Việt Nam dựa trên dữ liệu giá nông sản, thời tiết, tỷ giá USD/VND, nhiên liệu và hàng hóa thế giới.

**Mục tiêu:**
- Thu thập và lựa chọn nguồn dữ liệu.
- Làm sạch, chuẩn hóa và tích hợp dữ liệu.
- Khám phá các mối liên hệ giữa các biến.
- Trực quan hóa dữ liệu bằng Dashboard.
- Xây dựng và đánh giá các mô hình dự đoán.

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

- **Ngôn ngữ:** Python 3.x
- **Xử lý dữ liệu:** Pandas, NumPy
- **Thống kê:** SciPy, Statsmodels
- **Học máy:** Scikit-learn
- **Trực quan hóa:** Matplotlib, Seaborn
- **Dashboard:** Power BI
- **Môi trường:** Jupyter Notebook, VS Code

## 4. Bộ dữ liệu

Dự án sử dụng 6 file CSV thuộc các nhóm:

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

---

**Môn học:** DS111 – Phân tích Dữ liệu  
**Mục đích:** Học tập và thực hành phân tích dữ liệu bằng Python.