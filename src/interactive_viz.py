"""
Generate interactive HTML dashboard using Plotly
Suitable for web submission or interactive presentation
"""

from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = ROOT / "Level_1.xlsx"
OUTPUT_DIR = ROOT / "outputs"


def load_data() -> pd.DataFrame:
    df = pd.read_excel(DATA_FILE)
    return df.rename(columns=lambda col: col.strip())


def create_interactive_dashboard(df: pd.DataFrame) -> None:
    """Create interactive Plotly dashboard"""

    cobenefits = [
        "air_quality",
        "noise",
        "excess_cold",
        "excess_heat",
        "physical_activity",
        "diet_change",
        "congestion",
        "dampness",
        "road_safety",
        "road_repairs",
        "hassle_costs",
    ]

    # Main horizontal bar chart
    means = df[cobenefits].mean()
    means_norm = (means - means.min()) / (means.max() - means.min()) * 100
    means_norm = means_norm.sort_values(ascending=False)

    colors = ["#2ecc71" if v > 50 else "#e74c3c" for v in means_norm.values]
    labels = [col.replace("_", " ").title() for col in means_norm.index]

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            y=labels,
            x=means_norm.values,
            orientation="h",
            marker=dict(color=colors, line=dict(color="black", width=1)),
            text=means_norm.values.round(1),
            textposition="auto",
            hovertemplate="<b>%{y}</b><br>Impact Score: %{x:.1f}<extra></extra>",
        )
    )

    fig.update_layout(
        title={
            "text": "<b>UK Climate Action Co-Benefits: Interactive Analysis</b><br>"
            "<sub>Explore how climate solutions deliver multiple positive outcomes</sub>",
            "x": 0.5,
            "xanchor": "center",
        },
        xaxis_title="Impact Strength (Normalized 0-100)",
        yaxis_title="",
        height=700,
        width=1200,
        hovermode="closest",
        template="plotly_white",
        font=dict(size=11),
    )

    fig.add_annotation(
        text="<i>Data Source: UK Co-Benefits Atlas | Analysis: 46,426 small areas</i>",
        xref="paper",
        yref="paper",
        x=0.99,
        y=0.01,
        showarrow=False,
        xanchor="right",
        font=dict(size=9, color="#666666"),
    )

    output_path = OUTPUT_DIR / "competition_interactive.html"
    fig.write_html(output_path)
    print(f"✓ Saved: {output_path.name}")

    return fig


def create_multi_chart_interactive(df: pd.DataFrame) -> None:
    """Create multi-panel interactive visualization"""

    fig = make_subplots(
        rows=2,
        cols=2,
        subplot_titles=(
            "Co-Benefits Strength Comparison",
            "Top 15 Co-Benefit Hotspots",
            "Air Quality vs Physical Activity",
            "Economic Impact Distribution",
        ),
        specs=[
            [{"type": "bar"}, {"type": "bar"}],
            [{"type": "scatter"}, {"type": "histogram"}],
        ],
    )

    # Panel 1: Horizontal bar
    cobenefits = [
        "air_quality",
        "noise",
        "physical_activity",
        "diet_change",
        "road_safety",
        "excess_cold",
        "excess_heat",
        "dampness",
        "congestion",
        "hassle_costs",
        "road_repairs",
    ]
    means = df[cobenefits].mean()
    means_norm = (means - means.min()) / (means.max() - means.min()) * 100
    means_norm = means_norm.sort_values(ascending=True)

    fig.add_trace(
        go.Bar(
            y=[col.replace("_", " ").title() for col in means_norm.index],
            x=means_norm.values,
            orientation="h",
            marker_color="#3498db",
            name="Co-Benefits",
            hovertemplate="%{y}: %{x:.1f}<extra></extra>",
        ),
        row=1,
        col=1,
    )

    # Panel 2: Top areas
    top_areas = df.nlargest(15, "sum")[["small_area", "sum"]].sort_values(
        "sum", ascending=True
    )
    fig.add_trace(
        go.Bar(
            y=top_areas["small_area"],
            x=top_areas["sum"],
            orientation="h",
            marker_color="#e74c3c",
            name="Top Areas",
            hovertemplate="%{y}: %{x:.2f}<extra></extra>",
        ),
        row=1,
        col=2,
    )

    # Panel 3: Scatter
    sample_df = df.sample(min(3000, len(df)), random_state=42)
    fig.add_trace(
        go.Scatter(
            x=sample_df["air_quality"],
            y=sample_df["physical_activity"],
            mode="markers",
            marker=dict(size=5, color="#2ecc71", opacity=0.4),
            name="Areas",
            hovertemplate="Air Quality: %{x:.2f}<br>Physical Activity: %{y:.2f}<extra></extra>",
        ),
        row=2,
        col=1,
    )

    # Panel 4: Histogram
    fig.add_trace(
        go.Histogram(
            x=df["sum"],
            nbinsx=50,
            marker_color="#9b59b6",
            name="Distribution",
            hovertemplate="Composite Score: %{x:.2f}<br>Count: %{y}<extra></extra>",
        ),
        row=2,
        col=2,
    )

    fig.update_xaxes(title_text="Impact Score", row=1, col=1)
    fig.update_yaxes(title_text="", row=1, col=1)

    fig.update_xaxes(title_text="Composite Score", row=1, col=2)
    fig.update_yaxes(title_text="", row=1, col=2)

    fig.update_xaxes(title_text="Air Quality", row=2, col=1)
    fig.update_yaxes(title_text="Physical Activity", row=2, col=1)

    fig.update_xaxes(title_text="Composite Score", row=2, col=2)
    fig.update_yaxes(title_text="Frequency", row=2, col=2)

    fig.update_layout(
        title_text="<b>UK Co-Benefits Atlas: Multi-Dimensional Climate Impact Analysis</b>",
        height=900,
        width=1400,
        showlegend=False,
        template="plotly_white",
    )

    output_path = OUTPUT_DIR / "competition_interactive_multi.html"
    fig.write_html(output_path)
    print(f"✓ Saved: {output_path.name}")


def main() -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    df = load_data()

    print("\n" + "=" * 60)
    print("GENERATING INTERACTIVE VISUALIZATIONS")
    print("=" * 60 + "\n")

    create_interactive_dashboard(df)
    create_multi_chart_interactive(df)

    print("\n" + "=" * 60)
    print("✓ Interactive dashboards ready for web submission!")
    print("=" * 60)


if __name__ == "__main__":
    main()
