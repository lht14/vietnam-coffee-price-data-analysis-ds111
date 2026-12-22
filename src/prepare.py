"""Các hàm cho 5 bước xử lý dữ liệu (NB04) và hàm tạo đặc trưng (dùng chung NB04, NB07)."""
import pandas as pd

from src.config import KEY, MARKET

TARGET = "coffee_price_vnd_kg"
# Các cách ghi ô trống không chuẩn thường gặp (so sánh sau khi strip + lower)
TOKENS = ["?", ".", "-", "--", "n/a", "na", "nan", "null", "none", "unknown", "không rõ"]
# Gom 8 loại thời tiết thành 2 nhóm; "bầu trời quang đãng" chỉ 15 dòng (2,34%) nên gộp với nhóm mây
WEATHER_MAP = {"mây đen u ám": "không mưa", "mây cụm": "không mưa", "mây rải rác": "không mưa",
               "mây thưa": "không mưa", "bầu trời quang đãng": "không mưa",
               "mưa nhẹ": "mưa", "mưa vừa": "mưa", "mưa cường độ nặng": "mưa"}
# 21 đặc trưng ứng viên, chia theo nhóm
CANDIDATE_GROUPS = {
    "Giá quá khứ": ["price_lag1", "price_lag2", "price_ma7_prev", "price_change_lag1"],
    "Thị trường": ["robusta_lag1", "robusta_change_lag1", "robusta_vnd_kg_lag1", "usd_transfer_lag1",
                   "usd_spread_lag1", "diesel_lag1", "brent_lag1"],
    "Cờ khuyết": ["market_missing_lag1", "robusta_missing_lag1"],
    "Thời tiết": ["temperature_lag1", "humidity_lag1", "weather_group_lag1", "weather_fetch_hour_lag1",
                  "weather_fetched_0h_lag1"],
    "Lịch": ["day_of_week", "days_since_prev"],
    "Phân loại": ["region"],
}


def scan_missing_tokens(files):
    """Đọc từng file ở dạng chuỗi nguyên bản, đếm ô rỗng và ô dùng ký hiệu khuyết lạ."""
    rows = []
    for name, path in files.items():
        raw = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="utf-8-sig")
        norm = raw.apply(lambda s: s.str.strip().str.lower())
        rows.append({"File": name, "Số dòng": len(raw), "Ô rỗng": int((norm == "").sum().sum()),
                     "Ô dùng ký hiệu khuyết": int(norm.isin(TOKENS).sum().sum())})
    return pd.DataFrame(rows).set_index("File")


def validity_rules(df):
    """Đếm số dòng vi phạm 7 luật hợp lệ."""
    rules = {
        "Trùng (date, region)": df.duplicated(KEY),
        "Giá cà phê ≤ 0": df[TARGET] <= 0,
        "Độ ẩm ngoài [0, 100]": df["humidity_pct"].notna() & ~df["humidity_pct"].between(0, 100),
        "Nhiệt độ ngoài [0, 40]": df["temperature_c"].notna() & ~df["temperature_c"].between(0, 40),
        "Ngày trong tương lai": df["date"] > pd.Timestamp.today(),
        "Giá thị trường ≤ 0": (df[MARKET] <= 0).any(axis=1),
        "Giá bán USD < giá mua": df["usd_sell_vnd"] < df["usd_buy_vnd"],
    }
    return pd.DataFrame({"Số dòng vi phạm": {k: int(v.sum()) for k, v in rules.items()}})


def daily_market(df):
    """Bảng mức ngày của 6 biến thị trường: tạo cờ khuyết TRƯỚC, rồi forward-fill."""
    daily = df.groupby("date")[MARKET].first().sort_index()
    daily["market_missing"] = daily[MARKET].isna().any(axis=1).astype(int)
    daily["robusta_missing"] = daily["robusta_price_usd_tonne"].isna().astype(int)
    daily[MARKET] = daily[MARKET].ffill()   # chỉ lấy giá của phiên trước đó
    return daily


def add_fetch_hour(df, wraw):
    """Thêm giờ lấy dữ liệu thời tiết (giờ Việt Nam) từ cột fetched_at của file thô."""
    fetched = pd.to_datetime(wraw["fetched_at"], utc=True).dt.tz_convert("Asia/Ho_Chi_Minh")
    hours = wraw[["date", "target_region"]].rename(columns={"target_region": "region"})
    hours["weather_fetch_hour"] = fetched.dt.hour
    hours["weather_fetch_date"] = fetched.dt.tz_localize(None).dt.normalize()   # chỉ để kiểm tra rò rỉ
    df = df.merge(hours, on=KEY, how="left", validate="1:1").sort_values(["region", "date"]).reset_index(drop=True)
    # Dòng không có bản ghi thời tiết thì để trống, không coi là "lấy ngoài 0h"
    df["weather_fetched_0h"] = df["weather_fetch_hour"].eq(0).astype(float).where(df["weather_fetch_hour"].notna())
    return df


def make_features(df, daily):
    """Tạo 21 đặc trưng ứng viên, mỗi đặc trưng chỉ lấy từ các phiên TRƯỚC phiên t.
    df: bảng tỉnh–ngày đã sắp theo (region, date); daily: kết quả của daily_market()."""
    assert df.equals(df.sort_values(["region", "date"]).reset_index(drop=True)), "Chưa sắp theo region, date"
    df = df.copy()
    by_region = df.groupby("region")
    # Giá quá khứ của cùng tỉnh
    df["price_lag1"] = by_region[TARGET].shift(1)
    df["price_lag2"] = by_region[TARGET].shift(2)
    df["price_ma7_prev"] = by_region[TARGET].transform(lambda s: s.shift(1).rolling(7).mean())
    df["price_change_lag1"] = df["price_lag1"] - df["price_lag2"]
    # Biến mục tiêu phụ, KHÔNG dùng làm đặc trưng
    df["target_price_change"] = df[TARGET] - df["price_lag1"]
    # Thời tiết phiên trước
    weather = {"temperature_c": "temperature_lag1", "humidity_pct": "humidity_lag1",
               "weather_group": "weather_group_lag1", "weather_fetch_hour": "weather_fetch_hour_lag1",
               "weather_fetched_0h": "weather_fetched_0h_lag1"}
    for src, new in weather.items():
        df[new] = by_region[src].shift(1)
    # Lịch: biết trước khi dự báo
    df["day_of_week"] = df["date"].dt.dayofweek
    df["days_since_prev"] = by_region["date"].diff().dt.days
    df["month"] = df["date"].dt.month   # chỉ để mô tả và làm dashboard
    # Thị trường: dịch trên bảng mức ngày rồi ghép lại theo date
    robusta, usd = daily["robusta_price_usd_tonne"], daily["usd_transfer_vnd"]
    robusta_vnd = robusta * usd / 1000   # biến đổi đơn vị: USD/tấn → VND/kg
    market_lag = pd.DataFrame({
        "robusta_lag1": robusta.shift(1),
        "robusta_change_lag1": robusta_vnd.shift(1) - robusta_vnd.shift(2),
        "robusta_vnd_kg_lag1": robusta_vnd.shift(1),
        "usd_transfer_lag1": usd.shift(1),
        "usd_spread_lag1": (daily["usd_sell_vnd"] - daily["usd_buy_vnd"]).shift(1),
        "diesel_lag1": daily["diesel_price"].shift(1),
        "brent_lag1": daily["brent_price_usd_barrel"].shift(1),
        "market_missing_lag1": daily["market_missing"].shift(1),
        "robusta_missing_lag1": daily["robusta_missing"].shift(1),
    })
    df = df.merge(market_lag.reset_index(), on="date", how="left", validate="m:1")
    return df.sort_values(["region", "date"]).reset_index(drop=True)
