import pathlib

import matplotlib.pyplot as plt
import pandas as pd


def main() -> None:
    # macOSで日本語を表示できるフォントを優先して設定
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.sans-serif"] = ["Hiragino Sans", "Yu Gothic", "Meiryo"]
    plt.rcParams["axes.unicode_minus"] = False

    base_dir = pathlib.Path(__file__).resolve().parent
    csv_path = base_dir / "課題3.csv"

    df = pd.read_csv(csv_path)

    # 円グラフ: 所属ごとの参加者割合
    affiliation_counts = df["所属"].value_counts()
    plt.figure(figsize=(7, 7))
    plt.pie(
        affiliation_counts.values,
        labels=affiliation_counts.index,
        autopct="%1.1f%%",
        startangle=90,
        counterclock=False,
    )
    plt.title("所属ごとの参加者割合")
    plt.tight_layout()
    plt.savefig(base_dir / "pie_affiliation_ratio.png", dpi=300)
    plt.close()

    # 棒グラフ: 所属ごとの平均スコア
    affiliation_avg_score = (
        df.groupby("所属")["スコア"].mean().sort_values(ascending=False)
    )
    plt.figure(figsize=(8, 5))
    plt.bar(
        affiliation_avg_score.index,
        affiliation_avg_score.values,
        label="平均スコア",
    )
    plt.title("所属ごとの平均スコア")
    plt.xlabel("所属")
    plt.ylabel("スコア")
    plt.legend()
    plt.tight_layout()
    plt.savefig(base_dir / "bar_affiliation_avg_score.png", dpi=300)
    plt.close()

    # ヒストグラム: 全参加者のスコア分布
    plt.figure(figsize=(8, 5))
    plt.hist(df["スコア"], bins=8, edgecolor="black", label="スコア分布")
    plt.title("全参加者のスコア分布")
    plt.xlabel("スコア")
    plt.ylabel("人数")
    plt.legend()
    plt.tight_layout()
    plt.savefig(base_dir / "hist_score_distribution.png", dpi=300)
    plt.close()

    print("グラフ画像を保存しました。")


if __name__ == "__main__":
    main()
