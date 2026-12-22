"""Các hàm vẽ dùng chung: định dạng trục và ghi giá trị lên cột."""
import matplotlib.dates as mdates
import matplotlib.pyplot as plt

from src.config import vn_num

REGION_COLORS = {"Gia Lai": "#2a78b5", "Đắk Lắk": "#d1603d", "Đắk Nông": "#3b9c6b", "Lâm Đồng": "#8a5cb8"}


def thousands(ax, axis="y"):
    """Trục số viết kiểu 92.486 (dấu chấm ngăn hàng nghìn)."""
    formatter = plt.FuncFormatter(lambda v, _: vn_num(v, 0))
    target = ax.yaxis if axis == "y" else ax.xaxis
    target.set_major_formatter(formatter)


def day_month(ax):
    """Trục ngày viết kiểu 28/05."""
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))


def label_bars(ax, digits=0, signed=False):
    """Ghi giá trị lên đầu mỗi cột."""
    for bars in ax.containers:
        values = bars.datavalues
        labels = [("+" if signed and v > 0 else "") + vn_num(v, digits) for v in values]
        ax.bar_label(bars, labels=labels, fontsize=8, padding=2)
