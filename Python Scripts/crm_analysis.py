from typing import Tuple, Dict
import pandas as pd
import numpy as np
from scipy.stats import chi2_contingency
from scripts.config import CRM_ACTION_PLAN

# total customers, revenue, avg_monetary, avg_recency, avg_frequency, median_days,_between_orders, total_orders
def summary_kpis(segmented_rfm: pd.DataFrame) -> pd.DataFrame:
    df = segmented_rfm.copy()
    total_customers = len(df)
    total_revenue = df['monetary'].sum()

    df['days_between_orders'] = np.where(
        df['frequency'] > 1,
        (df['last_order_date'] - df['first_order_date']).dt.days / (df['frequency'] - 1),
        np.nan
    )

    summary = df.groupby('segment').agg(
        num_customers=('customer_id', 'count'),
        total_revenue=('monetary', 'sum'),
        avg_monetary=('monetary', 'mean'),
        avg_recency=('recency', 'mean'),
        avg_frequency=('frequency', 'mean'),
        median_days_between_orders=('days_between_orders', 'median'),
        total_orders=('frequency', 'sum')
    ).reset_index()

    summary['pct_total_customers'] = (summary['num_customers'] / total_customers) * 100
    summary['pct_total_revenue'] = (summary['total_revenue'] / total_revenue) * 100
    summary['avg_order_value'] = summary['total_revenue'] / summary['total_orders']

    summary = summary.sort_values(by='total_revenue', ascending=False).reset_index(drop=True)

    column_order = [
        'segment', 'num_customers', 'pct_total_customers', 'total_revenue',
        'pct_total_revenue', 'avg_monetary', 'avg_order_value', 'avg_recency',
        'avg_frequency', 'median_days_between_orders'
    ]
    return summary[column_order]

def channel_attribution(segmented_rfm: pd.DataFrame, customers: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame, float, bool]:
    channel_summary = pd.merge(
        segmented_rfm,
        customers[['customer_id', 'acquisition_channel']],
        on='customer_id',
        how='left'
    )

    count_ct = pd.crosstab(channel_summary['segment'], channel_summary['acquisition_channel'])
    pct_ct = pd.crosstab(channel_summary['segment'], channel_summary['acquisition_channel'], normalize='index') * 100

    chi2, p_val, dof, _ = chi2_contingency(count_ct)
    is_significant = p_val < 0.05

    return count_ct, pct_ct, p_val, is_significant


def signup_cohorts(segmented_rfm: pd.DataFrame, customers: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
    signup_summary = pd.merge(
        segmented_rfm,
        customers[['customer_id', 'signup_date']],
        on='customer_id',
        how='left'
    )
    signup_summary['signup_year'] = signup_summary['signup_date'].dt.year

    count_ct = pd.crosstab(signup_summary['segment'], signup_summary['signup_year'])
    pct_ct = pd.crosstab(signup_summary['segment'], signup_summary['signup_year'], normalize='index') * 100

    return count_ct, pct_ct


def crm_strategy_dataframe() -> pd.DataFrame:
    records = []
    for segment, details in CRM_ACTION_PLAN.items():
        records.append({
            "Segment": segment,
            "Strategic Priority": details["priority"],
            "Recommended CRM Action": details["action"],
            "Primary Success Metric": details["metric"]
        })
    return pd.DataFrame(records)