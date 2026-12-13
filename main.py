import sys
import time
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.files import load_from_sql_server

from scripts.config import (
    REFERENCE_DATE,
    CUSTOMER_SEGMENTS,
    SEGMENT_SUMMARY,
    OVERALL_SUMMARY,
    OUTPUT_FILES
)
from scripts.rfm_analysis import (
    rfm_analysis,
    rfm_quantiles,
    segment_customers
)
from scripts.crm_analysis import (
    summary_kpis,
    channel_attribution,
    signup_cohorts,
    crm_strategy_dataframe
)
from scripts.data_visualization import data_visualizations

def print_headline(text: str):
    print(f"\n{'-' * 80}")
    print(f"  {text}")
    print(f"{'-' * 80}\n")

def execution_pipeline():
    start_time = time.time()
    print_headline("CUSTOMER SEGMENTATION PIPELINE (RFM)")

    customers, qualifying_orders = load_from_sql_server()

    print(f" Total completed qualifying orders: {len(qualifying_orders):,}")
    print(f" Total realized net sales: ${qualifying_orders['order_total'].sum():,.2f}")

    # 3. RFM Calculation & Quintile Scoring
    print(f"\n Computing RFM Metrics (Last Snapshot Date: {REFERENCE_DATE.strftime('%Y-%m-%d')})")
    rfm_metrics = rfm_analysis(qualifying_orders, ref_date=REFERENCE_DATE)
    print(f"Qualifying active customers: {len(rfm_metrics):,}")

    scored_rfm = rfm_quantiles(rfm_metrics)
    segmented_rfm = segment_customers(scored_rfm)
    segmented_rfm.to_csv(OVERALL_SUMMARY, index=False)
    print(f" - Saved: {OVERALL_SUMMARY}")

    # 4. KPI Aggregation & Statistical Tests
    print("\n Aggregating Segment KPIs & Attribution Dynamics...")
    summary_df = summary_kpis(segmented_rfm)
    print("\n Segment Summary:")
    print(summary_df.to_string(index=False))

    _, _, channel_p_value, is_significant = channel_attribution(segmented_rfm, customers)
    print(f"\n Channel Attribution Significance (Chi-square): p-value = {channel_p_value:.4e} (Significant: {is_significant})")

    crm_strategy_df = crm_strategy_dataframe()
    print("\n Recommended CRM Action Matrix:")
    print(crm_strategy_df.to_string(index=False))

    # 5. Visualizations
    print(f"\n Data Visualization")
    data_visualizations(segmented_rfm, summary_df, customers, output_dir=OUTPUT_FILES)
    print(" Generating charts.")
    print("Charts Saved.")

    # 6. Deliverable Exports
    print("\n Saving Files")
    export_columns = [
        'customer_id', 'recency', 'frequency', 'monetary',
        'r_score', 'f_score', 'm_score', 'rfm_score', 'segment'
    ]
    segmented_rfm[export_columns].to_csv(CUSTOMER_SEGMENTS, index=False)
    summary_df.to_csv(SEGMENT_SUMMARY, index=False)
    print(f" Saved: {CUSTOMER_SEGMENTS}")
    print(f" Saved: {SEGMENT_SUMMARY}")

    elapsed = time.time() - start_time
    print_headline(f"PIPELINE COMPLETED SUCCESSFULLY IN {elapsed:.2f}s")

if __name__ == "__main__":
    execution_pipeline()