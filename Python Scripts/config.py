import pandas as pd
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Folder paths
CLEANED_FILES = PROJECT_DIR / "Cleaned Files"
OUTPUT_FILES = PROJECT_DIR / "Output Files"

# Create folders automatically
for folder in [CLEANED_FILES, OUTPUT_FILES]:
    folder.mkdir(parents=True, exist_ok=True)

# Input file paths
QUALIFYING_ORDERS_PATH = CLEANED_FILES / "qualifying_orders.csv"
CUSTOMERS_PATH = CLEANED_FILES / "customers.csv"
PRODUCTS_PATH = CLEANED_FILES / "products.csv"
ORDERS_PATH = CLEANED_FILES / "orders.csv"
ORDER_ITEMS_PATH = CLEANED_FILES / "order_items.csv"

# Output file paths
CUSTOMER_SEGMENTS = OUTPUT_FILES / "customer_segments.csv"
SEGMENT_SUMMARY = OUTPUT_FILES / "segment_summary.csv"
OVERALL_SUMMARY = OUTPUT_FILES / "overall_summary.csv"

# Analysis Parameters
REFERENCE_DATE = pd.Timestamp("2026-01-01")

# Scoring Quintiles
NUM_QUINTILES = 5
SCORE_LABELS = [1, 2, 3, 4, 5]
RECENCY_LABELS = [5, 4, 3, 2, 1]

# CRM Action Plan Dictionary
CRM_ACTION_PLAN = {
    "Champions": {
        "action": "VIP loyalty perks, early access to new lines, exclusive previews",
        "metric": "Repeat purchase rate & average order value (AOV)",
        "priority": "High Retention"
    },
    "Loyal Customers": {
        "action": "Loyalty tier rewards, personalized cross-selling, upsell recommendations",
        "metric": "Customer lifetime value (CLV) & cross-category expansion",
        "priority": "Value Maximization"
    },
    "Potential Loyalists": {
        "action": "Post-purchase engagement, category recommendations, 2nd-purchase incentive",
        "metric": "Conversion rate to 3rd qualifying purchase within 60 days",
        "priority": "Nurturing"
    },
    "New Customers": {
        "action": "Welcome onboarding drip series, brand intro, first-repeat incentive",
        "metric": "Second purchase rate within 30 days of initial order",
        "priority": "Activation"
    },
    "At Risk": {
        "action": "Personalized re-activation campaign, feedback survey, targeted discounts",
        "metric": "Reactivation rate (orders placed within 45 days)",
        "priority": "Win-Back"
    },
    "Needs Attention": {
        "action": "Engagement check-in email series, price-drop alerts on viewed categories",
        "metric": "Email open rate, click-through rate, and site re-engagement",
        "priority": "Re-engagement"
    },
    "Lost": {
        "action": "Deep discount reactivation email; if unresponsive, suppress from regular sends",
        "metric": "Reactivation rate (if < 2%, suppress to protect domain deliverability)",
        "priority": "Sunset / Cleanse"
    }
}
