# Customer Segmentation & RFM Analysis

> Segment customers by purchasing behavior using Recency, Frequency, and Monetary (RFM), and suggested CRM strategies.

---

## 📌 Business Scenario & Objective

The CRM team previously sent the same generic promotional emails to all customers, causing subscriber fatigue and declining engagement. Before the new year's campaign calendar is set, the team wants to group customers by how they actually buy so each group can get a different message.

### Key Business Questions Addressed:
1. **Customer Value Distribution:** Which customer tiers drive the vast majority of store revenue?
2. **At-Risk vs. Churned Accounts:** How many customers are slipping away, and what is the window of opportunity to intervene?
3. **Acquisition Attribution:** Do specific acquisition channels (e.g., Organic, Paid Social, Referrals) yield higher long-term customer lifetime value?
4. **Actionable CRM Strategy:** What specific incentive, messaging cadence, and primary KPI should guide each segment?

---

## Project Structure

```
RFM Customer Segmentation/
├── Datasets/                              
│   ├── orders.csv                          
│   ├── order_items.csv                     
│   ├── products.csv                        
│   └── customers.csv
├── Cleaned Files/                              
│   ├── orders.csv                          
│   ├── order_items.csv                     
│   ├── products.csv
│   ├── customers.csv                                                
│   └── qualifying_orders.csv                        
├── Python Scripts/                                
│   ├── __init__.py                         
│   ├── config.py                           
│   ├── files.py                      
│   ├── rfm_analysis.py                       
│   ├── crm_analysis.py                         
│   └── data_visualization.py                    
├── SQL/                                
│   ├── 01_ddl.sql              
│   ├── 02_table_creation.sql                 
│   ├── 03_data_load.sql            
│   ├── 04_data_cleaning.sql                               
│   └── 05_aggregate_table.sql
├── Power BI/                                
│   ├── customer_segmentation_rfm_dashboard.pbix              
│   ├── 1_screenshots.png                 
│   ├── 2_screenshots.png                                                      
│   └── 3_screenshots.png
├── Outputs/                                
│   ├── customer_segments.csv               
│   ├── segment_summary.csv
│   ├── overall_summary.csv       
│   ├── segment_distribution.png           
│   ├── revenue_share.png                   
│   ├── rfm_heatmap.png                     
│   ├── recency_frequency_scatter.png       
│   ├── segment_by_channel.png             
│   └── segment_by_signup_year.png     
├── main.py                                
├── customer_segmentation_rfm_analysis.ipynb                                   
└── README.md                           
```

---
## Data Cleaning 

- Identified and eliminated **38 duplicate `order_id`** records.
- **Price Imputation by verifying quantity and product price:**  missing `unit_price`** instances were matched against `products.csv` using product ID lookups.
- **Handled Inconsistencies in casing and whitespaces:** Standardized inconsistent category casing and parsed all datetime fields.

## Data Preparation

1. **Filtered Qualified Orders:** Prepared aggregated table with orders which are completed. Filtered out orders which are pending or cancelled (Completed (8,456 orders)).

```text
Line Net Revenue = (Quantity × Unit Price) - Discount Amount
Order Total      = Σ(Line Net Spend) + Shipping Fee
```

2. **RFM Scoring with Deterministic Tie-Breaking:** Standard quantile binning (`pd.qcut`) breaks down when many customers share identical purchase frequencies (e.g., 1 or 2 purchases). We resolved this by applying rank-based ordering prior to binning:

```python
# Frequency Quintile Scoring with Tie Handling
rfm['f_score'] = pd.qcut(rfm['frequency'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5])
```

- **Recency (R):** Lower days → Higher score (5 = most recent).
- **Frequency (F):** Higher orders → Higher score (5 = most frequent).
- **Monetary (M):** Higher spend → Higher score (5 = highest spend).


## 📊 Customer Segments 

Customers were classified into 7 distinct behavioral cohorts:

| Segment | Customer Count | % Total Customers | Total Revenue | % Revenue Share | Avg Order Value | Avg Recency | Avg Frequency | Avg Monetary | Median Cycle |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Loyal Customers** | 537 | 26.2% | $883,333.69| 47.04% | $235.61 | 265 days | 7.0 orders | $1644.94 | 40.5 days |
| **Champions** | 351 | 17.1% | $661,308.73 | 35.22% | $217.17 | 31 days | 8.7 orders | $1884.07 | 41.0 days |
| **Potential Loyalists** | 282 | 13.77% | $80,758.56 | 4.30% | $174.80 | 36 days | 1.6 orders | $286.37 | 47 days |
| **Needs Attention** | 328 | 16.02% | $78,471.89 | 4.17% | $216.17 | 206 days | 1.1 orders | $239.24 | 66.0 days |
| **Lost** | 267 | 13.04% | $75,584.37 | 4.02% | $199.95 | 495 days | 1.4 orders | $283.08 | 37.0 days |
| **At Risk** | 143 | 6.98% | $71,83.12 | 3.81% | $224.009 | 220 days | 2.2 orders | $501.28 | 63.0 days |
| **New Customers** | 139 | 6.79% | $26,300.3 | 1.40% | $189.21 | 35 days | 1.0 order | $189.21 | N/A

[Customer Segment Summary](Outputs/segment_summary.csv)

| Customer Distribution | Revenue Contribution |
| :---: | :---: |
| ![Segment Distribution](Outputs/segment_distribution.png) | ![Revenue Share](Outputs/revenue_share.png) |

### 💡 Key Findings
1. Champions and Loyal Customers are **43.33%** of customers driving **82.27%** of all revenue. Retaining this core group is important.
2. Potential Loyalists have ordered recently **(avg. 36 days)** and exhibit strong initial basket sizes ($174 AOV). Converting them to a 3rd purchase represents the increasing ROI opportunity.
3. Lost Customers have not transacted in an average of **495 days (~1.4 years)**. Rather than continuosly meassaging these customers, these accounts should be tested with one final re-activation discount and then suppressed.

---

## Statistical Testing & Attribution Insights

- **Chi-Square Test of Independence:** Examined whether initial customer acquisition channel impacts ultimate segment placement.
  - $\chi^2 \text{ test } p\text{-value} = 2.22 \times 10^{-6}$ (**Statistically Significant at $\alpha = 0.01$**)
- **Channel Findings:**
  - **Organic Search & Email** drive the highest conversion to **Champions** (over 57% of Champions originated here).
  - **Paid Social** exhibits higher drop-off rates, disproportionately populating **Needs Attention** and **Lost** cohorts.
- **Cohort Vintage Findings:**
  - **2023 Cohort:** 62% converted into **Loyal Customers**, demonstrating high long-term retention.
  - **2025 Cohort:** Primarily **New Customers** and **Potential Loyalists**; none appear in **Lost**, affirming data integrity.

---

## CRM Action Plan & Measurement Scorecard

| Segment | Strategic Priority | Recommended CRM Action | Primary Success Metric |
| :--- | :--- | :--- | :--- |
| **Champions** | High Retention | VIP perks, exclusive preview access to new product lines, priority customer support | Repeat purchase rate & 90-day AOV |
| **Loyal Customers** | Value Maximization | Multi-tier loyalty rewards, personalized category cross-sell recommendations | Customer Lifetime Value (CLV) & category expansion |
| **Potential Loyalists** | Growth / Nurturing | Post-purchase cross-sell emails, time-sensitive incentive for 3rd purchase | Conversion rate to 3rd order within 60 days |
| **New Customers** | Activation | 5-part onboarding welcome drip series, brand ethos intro, first-order follow-up | Second purchase rate within 30 days |
| **At Risk** | Win-Back | Personalized "We miss you" campaign with progressive discounts (10% $\rightarrow$ 20%) | Reactivation rate (purchase within 45 days) |
| **Needs Attention** | Re-engagement | Educational content, price drop alerts on recently viewed items, survey inquiry | Email CTR & 30-day website revisit rate |
| **Lost** | Sunset / Cleanse | Aggressive liquidation promotion; suppress unengaged accounts after 30 days | Deliverability protection & bounce rate $< 1\%$ |

---
