import pandas as pd
import numpy as np
from scripts.config import REFERENCE_DATE, NUM_QUINTILES, SCORE_LABELS, RECENCY_LABELS

# summarizes customer's last and first order date, order count, total purchase, difference between their last purchase and snapshot date.
def rfm_analysis(qualifying_orders: pd.DataFrame, ref_date: pd.Timestamp = REFERENCE_DATE) -> pd.DataFrame:
    rfm = qualifying_orders.groupby('customer_id').agg(
        last_order_date=('order_date', 'max'),
        first_order_date=('order_date', 'min'),
        frequency=('order_id', 'nunique'),
        monetary=('order_total', 'sum')
    ).reset_index()
    rfm['recency'] = (ref_date - rfm['last_order_date']).dt.days
    return rfm

# assign r, f, m scores to the customers
def rfm_quantiles(rfm: pd.DataFrame) -> pd.DataFrame:
    scored_rfm = rfm.copy()

    # Recency: Lower days = more recent = higher score (5)
    scored_rfm['r_score'] = pd.qcut(
        scored_rfm['recency'].rank(method='first', ascending=True),
        NUM_QUINTILES,
        labels=RECENCY_LABELS
    ).astype(int)
    
    # Frequency: Higher order count = higher score (5)
    scored_rfm['f_score'] = pd.qcut(
        scored_rfm['frequency'].rank(method='first', ascending=True),
        NUM_QUINTILES,
        labels=SCORE_LABELS
    ).astype(int)

    # Monetary: Higher spend = higher score (5)
    scored_rfm['m_score'] = pd.qcut(
        scored_rfm['monetary'].rank(method='first', ascending=True),
        NUM_QUINTILES,
        labels=SCORE_LABELS
    ).astype(int)

    # rfm = r * 100 + f * 100 + m
    scored_rfm['rfm_score'] = (
        scored_rfm['r_score'] * 100 +
        scored_rfm['f_score'] * 10 +
        scored_rfm['m_score']
    )

    return scored_rfm

# classification into segments based on r, f, m scores.
def assign_segment(row: pd.Series) -> str:
    r = row['r_score']
    f = row['f_score']
    m = row['m_score']

    if r >= 4 and f >= 4:
        return 'Champions'
    elif (f >= 4 and r < 4) or (f >= 3 and r >= 3 and m >= 4):
        return 'Loyal Customers'
    elif r >= 4 and f in [2, 3]:
        return 'Potential Loyalists'
    elif r >= 4 and f == 1:
        return 'New Customers'
    elif r in [2, 3] and f >= 3:
        return 'At Risk'
    elif r in [2, 3] and f in [1, 2]:
        return 'Needs Attention'
    elif r == 1:
        return 'Lost'
    else:
        return 'Needs Attention'

# assign segment to customers
def segment_customers(scored_rfm: pd.DataFrame) -> pd.DataFrame:
    segmented = scored_rfm.copy()
    segmented['segment'] = segmented.apply(assign_segment, axis=1)
    return segmented