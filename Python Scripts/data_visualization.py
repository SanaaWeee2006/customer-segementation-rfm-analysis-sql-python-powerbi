from pathlib import Path
from typing import Optional
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from scripts.config import OUTPUT_FILES

# styling theme
STYLE_THEME = "whitegrid"
PALETTE_NAME = "vlag"

def plotting_style():
    sns.set_theme(style=STYLE_THEME)
    plt.rcParams.update({
        'font.size': 12,
        'axes.labelsize': 13,
        'axes.titlesize': 15,
        'xtick.labelsize': 12,
        'ytick.labelsize': 12,
        'figure.titlesize': 18
    })

def segment_distribution(summary: pd.DataFrame, output_path: Optional[Path] = None) -> plt.Figure:
    
    plotting_style()
    fig, ax = plt.subplots(figsize=(10, 5), dpi=150)
    
    sorted_df = summary.sort_values(by='num_customers', ascending=True)
    sns.barplot(
        x='num_customers', y='segment', data=sorted_df, 
        hue='segment', palette=PALETTE_NAME, legend=False, ax=ax
    )
    
    ax.set_title("Customer Count by Segment", fontweight='bold', pad=15)
    ax.set_xlabel("Number of Customers")
    ax.set_ylabel("")

    # Annotation
    for p in ax.patches:
        width = p.get_width()
        ax.annotate(
            f"{int(width):,}",
            (width, p.get_y() + p.get_height() / 2.),
            ha='left', va='center',
            xytext=(6, 0),
            textcoords='offset points', fontweight='semibold'
        )

    plt.tight_layout()
    if output_path:
        fig.savefig(output_path, bbox_inches='tight')
    return fig

def revenue_share(summary: pd.DataFrame, output_path: Optional[Path] = None) -> plt.Figure:
    plotting_style()
    fig, ax = plt.subplots(figsize=(8, 8), dpi=150)

    colors = sns.color_palette(PALETTE_NAME, len(summary))
    wedges, texts, autotexts = ax.pie(
        summary['total_revenue'],
        labels=summary['segment'],
        autopct='%1.2f%%',
        startangle=140,
        colors=colors,
        pctdistance=0.75,
        wedgeprops=dict(width=0.4, edgecolor='white', linewidth=2)
    )

    for autotext in autotexts:
        autotext.set_fontsize(10)
        autotext.set_fontweight('bold')

    ax.set_title("Revenue Share by Segment", fontweight='bold', pad=20)
    plt.tight_layout()
    if output_path:
        fig.savefig(output_path, bbox_inches='tight')
    return fig


def rfm_heatmap(segmented_rfm: pd.DataFrame, output_path: Optional[Path] = None) -> plt.Figure:
    plotting_style()
    fig, ax = plt.subplots(figsize=(10, 8), dpi=150)

    heatmap_data = segmented_rfm.pivot_table(
        index='f_score', 
        columns='r_score',
        values='monetary',
        aggfunc='mean'
    ).sort_index(ascending=False)

    sns.heatmap(
        heatmap_data,
        annot=True,
        fmt=",.0f",
        cmap=PALETTE_NAME,
        cbar_kws={'label': 'Average Monetary Spend ($)'},
        ax=ax
    )

    ax.set_title("Average Spend by Recency & Frequency Score", fontweight='bold', pad=15)
    ax.set_xlabel("Recency Score (5 = Most Recent)", labelpad=10)
    ax.set_ylabel("Frequency Score (5 = Most Frequent)", labelpad=10)

    plt.tight_layout()
    if output_path:
        fig.savefig(output_path, bbox_inches='tight')
    return fig

def recency_vs_frequency(segmented_rfm: pd.DataFrame, output_path: Optional[Path] = None) -> plt.Figure:
    plotting_style()
    fig, ax = plt.subplots(figsize=(11, 6), dpi=150)

    sns.scatterplot(
        x='recency',
        y='frequency',
        hue='segment',
        data=segmented_rfm,
        alpha=0.75,
        palette="tab10",
        ax=ax,
        s=40
    )

    ax.set_title("Recency vs. Frequency by Customer Segment", fontweight='bold', pad=15)
    ax.set_xlabel("Recency (Days since last qualifying order)")
    ax.set_ylabel("Frequency (Total qualifying orders)")
    ax.legend(bbox_to_anchor=(1.02, 1), loc='upper left', frameon=True)

    plt.tight_layout()
    if output_path:
        fig.savefig(output_path, bbox_inches='tight')
    return fig


def segment_by_channel(pct_channel_ct: pd.DataFrame, output_path: Optional[Path] = None) -> plt.Figure:
    plotting_style()
    fig, ax = plt.subplots(figsize=(12, 6), dpi=150)

    pct_channel_ct.plot(
        kind='bar',
        stacked=True,
        colormap=PALETTE_NAME,
        ax=ax
    )

    ax.set_title("Segment Composition by Acquisition Channel (%)", fontweight='bold', pad=15)
    ax.set_xlabel("Segment")
    ax.set_ylabel("Percentage (%)")
    ax.legend(title='Channel', bbox_to_anchor=(1.02, 1), loc='upper left')
    plt.xticks(rotation=40, ha='right')

    plt.tight_layout()
    if output_path:
        fig.savefig(output_path, bbox_inches='tight')
    return fig


def segment_by_cohort(pct_cohort_ct: pd.DataFrame, output_path: Optional[Path] = None) -> plt.Figure:
    plotting_style()
    fig, ax = plt.subplots(figsize=(12, 6), dpi=150)

    pct_cohort_ct.plot(
        kind='bar',
        stacked=True,
        colormap=PALETTE_NAME,
        ax=ax
    )

    ax.set_title("Segment Composition by Signup Year (%)", fontweight='bold', pad=15)
    ax.set_xlabel("Segment")
    ax.set_ylabel("Percentage (%)")
    ax.legend(title='Signup Year', bbox_to_anchor=(1.02, 1), loc='upper left')
    plt.xticks(rotation=40, ha='right')

    plt.tight_layout()
    if output_path:
        fig.savefig(output_path, bbox_inches='tight')
    return fig


def data_visualizations(
    segmented_rfm: pd.DataFrame,
    summary: pd.DataFrame,
    customers: pd.DataFrame,
    output_dir: Path = OUTPUT_FILES
):

    from scripts.crm_analysis import channel_attribution, signup_cohorts
    
    # 1. Distribution
    segment_distribution(summary, output_path=output_dir / "segment_distribution.png")
    plt.close()

    # 2. Revenue Share
    revenue_share(summary, output_path=output_dir / "revenue_share.png")
    plt.close()

    # 3. RFM Heatmap
    rfm_heatmap(segmented_rfm, output_path=output_dir / "rfm_heatmap.png")
    plt.close()

    # 4. Scatter Plot
    recency_vs_frequency(segmented_rfm, output_path=output_dir / "recency_frequency_scatter.png")
    plt.close()

    # 5. Channel attribution
    _, pct_channel, _, _ = channel_attribution(segmented_rfm, customers)
    segment_by_channel(pct_channel, output_path=output_dir / "segment_by_channel.png")
    plt.close()

    # 6. Signup cohorts
    _, pct_cohort = signup_cohorts(segmented_rfm, customers)
    segment_by_cohort(pct_cohort, output_path=output_dir / "segment_by_signup_year.png")
    plt.close()