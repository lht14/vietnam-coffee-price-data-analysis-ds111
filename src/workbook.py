"""Tạo workbook DS111_Nhom08_Workbook.xlsx: kế hoạch và dữ liệu từ thô đến hoàn chỉnh.
Chạy từ thư mục gốc dự án, sau NB02–NB06:  python -m src.workbook"""
import sys

import pandas as pd
from openpyxl.utils import get_column_letter

from src.config import ABT, DICTIONARY, INTEGRATED, MARKET, MODELS, PATHS, PROJECT, RAW, read_json
from src.prepare import WEATHER_MAP, add_fetch_hour, daily_market, make_features

FILL = "[NHÓM ĐIỀN]"
THANG, TAI, QUAN = "Lê Hữu Thắng", "Nguyễn Tài", "Nguyễn Nhã Quân"
PLAN = [  # (giai đoạn CRISP-DM, công việc, sản phẩm, người làm) theo phụ lục phân công của báo cáo
    ("Hiểu bài toán", "Đề xuất ý tưởng đề tài; điều phối và theo dõi tiến độ", "Đề tài, kế hoạch", THANG),
    ("Hiểu bài toán", "Tham gia đề xuất ý tưởng đề tài", "Đề tài", f"{TAI}, {QUAN}"),
    ("Hiểu dữ liệu", "Thu thập và tổng hợp dữ liệu (API dulieu.dev, tích hợp 5 nhóm nguồn)", "NB01, NB02", QUAN),
    ("Hiểu dữ liệu", "Phân tích thăm dò dữ liệu (EDA)", "NB03", THANG),
    ("Chuẩn bị dữ liệu", "Tiền xử lý 5 bước và tạo đặc trưng", "NB04, coffee_abt.csv", FILL),
    ("Mô hình hóa", "Xây dựng, huấn luyện và tối ưu các mô hình", "NB05, best_config.json", TAI),
    ("Đánh giá", "Kiểm tra, đánh giá và so sánh hiệu quả các mô hình", "NB06, test_results.csv", TAI),
    ("Triển khai", "Xây dựng và triển khai dashboard Power BI", "dashboard/*.csv, file Power BI", QUAN),
    ("Báo cáo", "Biên soạn phần 1–4 của báo cáo", "Báo cáo", THANG),
    ("Báo cáo", "Biên soạn phần 5–6 của báo cáo", "Báo cáo", TAI),
    ("Báo cáo", "Biên soạn phần 7 của báo cáo; thiết kế slide", "Báo cáo, slide", QUAN),
]


def source_table():
    """Mỗi file thô: số dòng, nguồn, khoảng ngày."""
    rows = []
    for name, path in RAW.items():
        d = pd.read_csv(path, encoding="utf-8-sig", low_memory=False)
        sources = ", ".join(sorted(d["source"].dropna().unique()))
        rows.append({"File": path.name, "Nhóm": name, "Số dòng": len(d), "Nguồn": sources,
                     "Từ ngày": d["date"].min(), "Đến ngày": d["date"].max()})
    return pd.DataFrame(rows)


def steps_table(raw, abt):
    """Số dòng và số ô trống trước / sau mỗi bước của NB04, tính lại bằng các hàm trong src/prepare.py."""
    daily = daily_market(raw)
    s1 = raw.drop(columns=MARKET).merge(daily.reset_index(), on="date").sort_values(["region", "date"])
    s1 = s1.reset_index(drop=True).assign(weather_conditions=lambda d: d["weather_conditions"].fillna("Không rõ"))
    s3 = s1.assign(weather_group=s1["weather_conditions"].map(WEATHER_MAP).fillna("Không rõ"))
    wraw = pd.read_csv(RAW["weather"], encoding="utf-8-sig", parse_dates=["date"])
    s3 = make_features(add_fetch_hour(s3, wraw), daily)
    shape = lambda d: (len(d), int(d.isna().sum().sum()))
    rows = [("1. Khuyết", "Cờ khuyết, forward-fill, 'Không rõ'", shape(raw), shape(s1)),
            ("2. Định dạng", "Ép kiểu (coerce), tên tỉnh, trùng lặp, 7 luật", shape(s1), shape(s1)),
            ("3. Đặc trưng", "Gom thời tiết, quy đổi Robusta, tạo 21 đặc trưng trễ", shape(s1), shape(s3)),
            ("4. Mã hóa", "One-Hot trong Pipeline, fit chỉ trên train (không đổi ABT)", shape(s3), shape(s3)),
            ("5. Loại bỏ", "Dòng khởi động, 5 đặc trưng ứng viên, cột của phiên t", shape(s3), shape(abt))]
    return pd.DataFrame([{"Bước": b, "Việc làm": v, "Số dòng trước": x[0], "Số dòng sau": y[0],
                          "Ô trống trước": x[1], "Ô trống sau": y[1]} for b, v, x, y in rows])


def main():
    sys.stdout.reconfigure(encoding="utf-8")   # để cmd của Windows in được tiếng Việt
    raw = pd.read_csv(INTEGRATED, parse_dates=["date"])
    abt = pd.read_csv(ABT, parse_dates=["date"])
    dictionary = read_json(DICTIONARY)
    readme = pd.DataFrame({"Nội dung": [
        "Workbook đồ án DS111 – Nhóm 8: kế hoạch và dữ liệu từ thô đến hoàn chỉnh.",
        "Tạo bằng lệnh: python -m src.workbook (chạy sau NB02–NB06).",
        "KeHoach: công việc theo CRISP-DM; NguonDuLieu: 6 file thô; TuDienDuLieu: ý nghĩa các cột.",
        "1_TichHop (644 dòng) → 2_XuLy (5 bước) → 3_ABT (616 dòng) → 4_CauHinh (132 cấu hình) → 5_KetQua.",
        f"Ngày bắt đầu, ngày kết thúc và các ô {FILL}: nhóm tự điền."]})
    sheets = {
        "README": readme,
        "KeHoach": pd.DataFrame(PLAN, columns=["Giai đoạn", "Công việc", "Sản phẩm", "Người làm"])
                     .assign(**{"Bắt đầu": FILL, "Kết thúc": FILL}),
        "NguonDuLieu": source_table(),
        "TuDienDuLieu": pd.DataFrame([(bang, c, y) for bang, cols in dictionary.items() for c, y in cols.items()],
                                     columns=["Bảng", "Cột", "Ý nghĩa"]),
        "1_TichHop": raw,
        "2_XuLy": steps_table(raw, abt),
        "3_ABT": abt,
        "4_CauHinh": pd.read_csv(MODELS / "validation_results.csv"),
        "5_KetQua": pd.read_csv(MODELS / "test_results.csv"),
    }
    out = PROJECT / PATHS["workbook"]
    out.parent.mkdir(exist_ok=True)
    with pd.ExcelWriter(out, engine="openpyxl", datetime_format="dd/mm/yyyy") as writer:
        for name, table in sheets.items():
            table.to_excel(writer, sheet_name=name, index=False)
            ws = writer.sheets[name]
            ws.freeze_panes = "A2"   # cố định dòng tiêu đề
            for i, col in enumerate(table.columns, start=1):
                width = max(len(str(col)), *(len(str(v)) for v in table[col].head(200)))
                ws.column_dimensions[get_column_letter(i)].width = min(width + 2, 60)
    print("Đã tạo", out.relative_to(PROJECT), {k: v.shape for k, v in sheets.items()})


if __name__ == "__main__":
    main()
