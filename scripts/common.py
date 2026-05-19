import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns
from pathlib import Path

sns.set_style("darkgrid")
sns.set_context("paper")

data_path = Path("../data/processed/cleaned_data.csv")

colours = {
    "etf":       "#636EFA",
    "benchmark": "#EF553B",
    "active":    "#00CC96",
}


def load_etf_data() -> pd.DataFrame:
    etf_data = pd.read_csv(data_path, parse_dates=["Date"])
    etf_data["Tracking Difference"] = (etf_data["ETF Rebased"] - etf_data["Benchmark Rebased"]).round(2)
    etf_data["Active Return"]       = (etf_data["ETF Daily Return (%)"] - etf_data["Benchmark Daily Return (%)"]).round(4)
    etf_data["Rolling TE 30d"]      = (etf_data["Active Return"].rolling(30).std() * (252 ** 0.5)).round(4)
    etf_data["Rolling TE 60d"]      = (etf_data["Active Return"].rolling(60).std() * (252 ** 0.5)).round(4)
    return etf_data


def plot_cumulative_returns(etf_data: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(8, 5), dpi=120)

    sns.lineplot(data=etf_data, x="Date", y="ETF Rebased", color=colours["etf"],
                 linewidth=1, label="iShares Euro Corp Bond ETF", ax=ax)
    sns.lineplot(data=etf_data, x="Date", y="Benchmark Rebased", color=colours["benchmark"],
                 linewidth=1.25, label="Bloomberg Euro Corp Index", ax=ax)

    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="white",
              framealpha=1, fancybox=False, fontsize=8)
    ax.margins(x=0.01)
    ax.set_title("iShares Euro Corp Bond ETF vs Bloomberg Euro Corp Index", pad=10)
    ax.set_ylabel("Indexed Return")
    ax.set_xlabel("")
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7]))
    sns.despine(left=True)
    plt.tight_layout()
    plt.show()


def plot_tracking_difference(etf_data: pd.DataFrame) -> None:
    current_td = etf_data["Tracking Difference"].dropna().iloc[-1]

    fig, ax = plt.subplots(figsize=(8, 5), dpi=120)

    sns.lineplot(data=etf_data, x="Date", y="Tracking Difference", color=colours["etf"],
                 linewidth=1, label=f"Latest: {current_td:+.2f} pp", ax=ax)

    ax.legend(loc="upper right", frameon=True, facecolor="white", edgecolor="white",
              framealpha=1, fancybox=False, fontsize=8)
    ax.margins(x=0.01)
    ax.set_title("Cumulative Tracking Difference: iShares Euro Corp Bond ETF", pad=10)
    ax.set_ylabel("Tracking Difference (pp)")
    ax.set_xlabel("")
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7]))
    sns.despine(left=True)
    plt.tight_layout()
    plt.show()


def plot_active_return_distribution(etf_data: pd.DataFrame) -> None:
    current_active = etf_data["Active Return"].dropna().iloc[-1]

    fig, ax = plt.subplots(figsize=(8, 5), dpi=120)

    sns.histplot(data=etf_data, x="Active Return", color=colours["etf"],
                 bins=11, ax=ax, edgecolor="white", stat="probability")
    ax.axvline(current_active, color=colours["benchmark"], linewidth=1.2, linestyle="--",
               label=f"Latest: {current_active:+.2f} pp")

    ax.legend(loc="upper right", frameon=True, facecolor="white", edgecolor="white",
              framealpha=1, fancybox=False, fontsize=8)
    ax.set_title("Daily Active Return Distribution: iShares Euro Corp Bond ETF", pad=10)
    ax.set_xlabel("Daily Active Return (pp)")
    ax.set_ylabel("Probability")
    sns.despine(left=True)
    plt.tight_layout()
    plt.show()


def plot_rolling_tracking_error(etf_data: pd.DataFrame) -> None:
    current_te_30d = etf_data["Rolling TE 30d"].dropna().iloc[-1]
    current_te_60d = etf_data["Rolling TE 60d"].dropna().iloc[-1]

    fig, ax = plt.subplots(figsize=(8, 5), dpi=120)

    sns.lineplot(data=etf_data, x="Date", y="Rolling TE 30d", color=colours["etf"],
                 linewidth=1.25, label=f"Latest (30d): {current_te_30d:.2f} pp", ax=ax)
    sns.lineplot(data=etf_data, x="Date", y="Rolling TE 60d", color=colours["benchmark"],
                 linewidth=1.25, label=f"Latest (60d): {current_te_60d:.2f} pp", ax=ax)

    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="white",
              framealpha=1, fancybox=False, fontsize=8)
    ax.margins(x=0.01)
    ax.set_title("Rolling Tracking Error: iShares Euro Corp Bond ETF", pad=10)
    ax.set_ylabel("Annualised Tracking Error (pp)")
    ax.set_xlabel("")
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7]))
    sns.despine(left=True)
    plt.tight_layout()
    plt.show()


def build_summary_table(etf_data: pd.DataFrame, ter: float, securities_lending_return: float) -> pd.DataFrame:
    n_years       = len(etf_data) / 252
    total_td      = etf_data["Tracking Difference"].dropna().iloc[-1]
    expected_drag = -(ter * n_years)
    slr_benefit   = securities_lending_return * n_years
    net_expected  = -((ter - securities_lending_return) * n_years)
    ann_te        = etf_data["Active Return"].std() * (252 ** 0.5)

    return pd.DataFrame({
        "Metric": [
            "Total Tracking Difference (pp)",
            "Expected Gross TER Drag (pp)",
            "Securities Lending Benefit (pp)",
            "Net Expected Drag (pp)",
            "Full-Period Annualised TE (pp)"
        ],
        "Value": [
            f"{total_td:+.2f}",
            f"{expected_drag:+.2f}",
            f"{slr_benefit:+.2f}",
            f"{net_expected:+.2f}",
            f"{ann_te:.2f}"
        ]
    })