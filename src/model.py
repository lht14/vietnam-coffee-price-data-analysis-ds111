"""Mô hình: bộ tiền xử lý, pipeline, dự đoán giá, thang đo, lưu và đọc cấu hình đã chọn."""
import json

import numpy as np
from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, RobustScaler, StandardScaler

from src.config import BEST_CONFIG, SEED, read_json

TARGET_ALT = "target_price_change"
ROBUST = ["humidity_lag1", "temperature_lag1"]   # có ngoại lệ nên dùng RobustScaler


def make_preprocessors(numeric, categorical, flags):
    """Trả về hai ColumnTransformer CHƯA fit: cho Linear Regression và cho Random Forest."""
    standard = [c for c in numeric if c not in ROBUST]
    lr = ColumnTransformer([
        ("onehot", OneHotEncoder(drop="first", handle_unknown="ignore", sparse_output=False), categorical),
        ("robust", RobustScaler(), ROBUST),
        ("standard", StandardScaler(), standard),
        ("flags", "passthrough", flags)])
    rf = ColumnTransformer([
        ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False), categorical),
        ("numeric", "passthrough", numeric + flags)])
    return lr, rf


def make_pipeline(preprocessor, model_name, features, params):
    """Pipeline = bộ tiền xử lý (chỉ giữ các cột trong features) + mô hình, chưa fit."""
    pre = clone(preprocessor)
    steps = [(name, trans, [c for c in cols if c in features]) for name, trans, cols in pre.transformers]
    pre.transformers = [s for s in steps if s[2]]
    assert sorted(c for s in pre.transformers for c in s[2]) == sorted(features)
    if model_name == "Linear Regression":
        model = LinearRegression()
    else:
        # n_jobs=1 để các cây cộng dự đoán theo thứ tự cố định, kết quả tái lập được từng chữ số
        model = RandomForestRegressor(random_state=SEED, n_jobs=1, **params)
    return Pipeline([("preprocess", pre), ("model", model)])


def predict_price(pipe, data, features, target):
    """Dự đoán GIÁ. Nếu mô hình học target_price_change thì cộng lại giá phiên trước."""
    pred = pipe.predict(data[features])
    if target == TARGET_ALT:
        pred = pred + data["price_lag1"].to_numpy()
    return pred


def scores(y_true, y_pred):
    """Ba thang đo của bài toán hồi quy: MSE, RMSE (VND/kg), R²."""
    mse = mean_squared_error(y_true, y_pred)
    return {"MSE": mse, "RMSE": np.sqrt(mse), "R²": r2_score(y_true, y_pred)}


def rmse(errors):
    """RMSE từ một dãy sai số (dự đoán − thật)."""
    return float(np.sqrt((errors ** 2).mean()))


def save_best_config(config):
    """Lưu cấu hình đã chọn ra configs/best_config.json."""
    BEST_CONFIG.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def load_best_config():
    """Đọc configs/best_config.json."""
    return read_json(BEST_CONFIG)
