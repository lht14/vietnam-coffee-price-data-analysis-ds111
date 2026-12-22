"""Cấu hình chung: đường dẫn, hằng số, đọc features.json và các hàm định dạng số."""
import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# Thư mục gốc dự án là thư mục cha của src/. Mọi đường dẫn khai báo trong configs/paths.json
PROJECT = Path(__file__).resolve().parents[1]
PATHS = json.loads((PROJECT / "configs" / "paths.json").read_text(encoding="utf-8"))
RAW = {name: PROJECT / path for name, path in PATHS["raw_files"].items()}
INTEGRATED = PROJECT / PATHS["processed_files"]["integrated"]
ABT = PROJECT / PATHS["processed_files"]["abt"]
FEATURES_FILE = PROJECT / PATHS["features_config"]
BEST_CONFIG = PROJECT / PATHS["best_config"]
DICTIONARY = PROJECT / PATHS["data_dictionary"]
MODELS = PROJECT / PATHS["models_dir"]
DASHBOARD = PROJECT / PATHS["dashboard_dir"]

SEED = 42
KEY = ["date", "region"]
REGIONS = ["Gia Lai", "Đắk Lắk", "Đắk Nông", "Lâm Đồng"]
MARKET = ["usd_buy_vnd", "usd_sell_vnd", "usd_transfer_vnd", "diesel_price",
          "robusta_price_usd_tonne", "brent_price_usd_barrel"]
DOW = ["T2", "T3", "T4", "T5", "T6", "T7", "CN"]


def read_json(path):
    """Đọc một file JSON (UTF-8)."""
    return json.loads(Path(path).read_text(encoding="utf-8"))


def load_features():
    """Đọc features.json, trả về (cấu hình, danh sách 16 đặc trưng)."""
    cfg = read_json(FEATURES_FILE)
    features = cfg["features_numeric"] + cfg["features_categorical"] + cfg["features_flags"]
    return cfg, features


def setup(decimals=2):
    """Cài đặt hiển thị bảng và biểu đồ dùng chung cho mọi notebook."""
    pd.set_option("display.max_columns", 50)
    pd.set_option("display.max_colwidth", None)
    pd.set_option("display.float_format", lambda x: f"{x:,.{decimals}f}")
    plt.rcParams.update({"figure.dpi": 110, "axes.titleweight": "bold", "axes.grid": True, "grid.alpha": 0.3,
                         "axes.axisbelow": True})


def vn_num(x, digits=None):
    """Viết số kiểu báo cáo: dấu chấm ngăn hàng nghìn, dấu phẩy thập phân, dấu trừ '−'.
    digits=None: số nguyên thì không có phần thập phân, số lẻ lấy 2 chữ số."""
    if digits is None:
        digits = 0 if float(x).is_integer() else 2
    return f"{x:,.{digits}f}".translate(str.maketrans(",.", ".,")).replace("-", "−")


def fmt_p(p):
    """Định dạng p-value: ghi '< 0.001' thay cho 0.000."""
    if pd.isna(p):
        return "–"
    return "< 0.001" if p < 0.001 else f"{p:.3f}"
