from pathlib import Path
from typing import Sequence

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "Level_1.xlsx"
OUTPUT_DIR = ROOT / "outputs"


def load_data() -> pd.DataFrame:
    df = pd.read_excel(DATA_FILE)
    df = df.rename(columns=lambda col: col.strip())
    return df


def ensure_output_dir() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)


def save_correlation_heatmap(df: pd.DataFrame, numeric_cols: Sequence[str]) -> None:
    corr = df[numeric_cols].corr()
    plt.figure(figsize=(10, 8))
    sns.heatmap(
        corr,
        cmap="rocket_r",
        center=0,
        square=True,
        linewidths=0.4,
        cbar_kws={"label": "Pearson r"},
    )
    plt.title("Correlation across metrics", loc="left")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "correlation_heatmap.png", dpi=300)
    plt.close()


def save_feature_distributions(df: pd.DataFrame, features: Sequence[str]) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    palette = sns.color_palette("rocket", len(features))
    for ax, col, color in zip(axes.flat, features, palette):
        sns.histplot(data=df, x=col, kde=True, color=color, ax=ax)
        ax.set_title(f"Distribution of {col.replace('_', ' ')}", loc="left")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "feature_distributions.png", dpi=300)
    plt.close(fig)


def save_top_sum_chart(df: pd.DataFrame, top_n: int = 15) -> None:
    top = df.nlargest(top_n, "sum")[["small_area", "sum"]]
    plt.figure(figsize=(10, 8))
    sns.barplot(
        data=top,
        y="small_area",
        x="sum",
        hue="small_area",
        palette="magma",
        order=top["small_area"],
        legend=False,
    )
    plt.title(f"Top {top_n} areas by composite score", loc="left")
    plt.xlabel("Composite score (sum)")
    plt.ylabel("Small area")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "top_composite_scores.png", dpi=300)
    plt.close()


def save_relationship_scatter(df: pd.DataFrame) -> None:
    rel_df = df[["noise", "physical_activity", "sum"]].dropna()
    fig, axes = plt.subplots(1, 2, figsize=(14, 5), sharey=True)
    scatter_conf = {"alpha": 0.25, "s": 12, "color": "#94346c"}
    line_conf = {"color": "#173f5f"}

    sns.regplot(
        data=rel_df,
        x="noise",
        y="sum",
        scatter_kws=scatter_conf,
        line_kws=line_conf,
        ax=axes[0],
    )
    axes[0].set_title("Noise vs composite score", loc="left")

    sns.regplot(
        data=rel_df,
        x="physical_activity",
        y="sum",
        scatter_kws=scatter_conf,
        line_kws=line_conf,
        ax=axes[1],
    )
    axes[1].set_title("Physical activity vs composite score", loc="left")

    for ax in axes:
        ax.set_xlabel(ax.get_xlabel().replace("_", " "))
        ax.set_ylabel("Composite score (sum)")

    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "relationships.png", dpi=300)
    plt.close(fig)


def main() -> None:
    sns.set_theme(style="whitegrid", palette="rocket")
    ensure_output_dir()
    df = load_data()
    numeric_cols = df.select_dtypes(include="number").columns
    features = ["air_quality", "noise", "physical_activity", "sum"]

    save_correlation_heatmap(df, numeric_cols)
    save_feature_distributions(df, features)
    save_top_sum_chart(df)
    save_relationship_scatter(df)

    print(f"Visualizations saved to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
