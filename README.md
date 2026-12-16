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

1. **Filtered Qualified Orders:** Prepared aggregated table with orders which are completed. Filtered out orders which are pending or cancelled (Completed (8,456 orders)) in SQL Server.

```text
Line Net Revenue = (Quantity × Unit Price) - Discount Amount
Order Total      = Σ(Line Net Spend) + Shipping Fee
```

2. Developed python pipeline for rfm analysis, crm plans, and data visualization scripts. Build `main.py` to execute the pipeline.
   
3. **RFM Scoring with Deterministic Tie-Breaking:** Standard quantile binning (`pd.qcut`) breaks down when many customers share identical purchase frequencies (e.g., 1 or 2 purchases). We resolved this by applying rank-based ordering prior to binning:

```python
# Frequency Quintile Scoring with Tie Handling
rfm['f_score'] = pd.qcut(rfm['frequency'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5])
```

- **Recency (R):** Lower days → Higher score (5 = most recent).
- **Frequency (F):** Higher orders → Higher score (5 = most frequent).
- **Monetary (M):** Higher spend → Higher score (5 = highest spend).

## RFM Scoring Logic

| Segment | Logic | Description |
|:---|:---|:---|
| **Champions** | $(R \geq 4)$ and $(F \geq 4)$ | Bought recently, buy frequently, and generate top revenue. |
| **Loyal Customers** | $(F \geq 4 \text{ and } R < 4)$ or $(F \geq 3 \text{ and } R \geq 3 \text{ and } M \geq 4)$ | Steady repeat buyers with strong historical engagement. |
| **Potential Loyalists** | $R \geq 4$ and $F \in \{2,3\}$ | Recent buyers with multiple purchases; prime candidates for loyalty. |
| **New Customers** | $R \geq 4$ and $F = 1$ | First-time buyers acquired recently who require onboarding. |
| **At Risk** | $R \in \{2,3\}$ and $F \geq 3$ | Former repeat buyers who have not purchased recently. |
| **Needs Attention** | $R \in \{2,3\}$ and $F \in \{1,2\}$ | Low frequency and drifting recency; slipping engagement. |
| **Lost** | $R = 1$ | Haven't purchased in a very long time; inactive accounts. |

## Customer Segments 

Customers were classified into 7 distinct behavioral cohorts:

| Segment | Customer Count | % Total Customers | Total Revenue | % Revenue Share | Avg Order Value | Avg Recency | Avg Frequency | Avg Monetary | Median Days Between Orders |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Loyal Customers** | 537 | 26.2% | $883,333.69| 47.04% | $235.61 | 265 days | 7.0 orders | $1644.94 | 40.5 days |
| **Champions** | 351 | 17.1% | $661,308.73 | 35.22% | $217.17 | 31 days | 8.7 orders | $1884.07 | 41.0 days |
| **Potential Loyalists** | 282 | 13.77% | $80,758.56 | 4.30% | $174.80 | 36 days | 1.6 orders | $286.37 | 47 days |
| **Needs Attention** | 328 | 16.02% | $78,471.89 | 4.17% | $216.17 | 206 days | 1.1 orders | $239.24 | 66.0 days |
| **Lost** | 267 | 13.04% | $75,584.37 | 4.02% | $199.95 | 495 days | 1.4 orders | $283.08 | 37.0 days |
| **At Risk** | 143 | 6.98% | $71,683.12 | 3.81% | $224.01 | 220 days | 2.2 orders | $501.28 | 63.0 days |
| **New Customers** | 139 | 6.79% | $26,300.3 | 1.40% | $189.21 | 35 days | 1.0 order | $189.21 | N/A

[Customer Segment Summary](Outputs/segment_summary.csv)

| Customer Distribution | Revenue Contribution |
| :---: | :---: |
| ![Segment Distribution](Outputs/segment_distribution.png) | ![Revenue Share](Outputs/revenue_share.png) |

### 💡 Key Findings
1. **Revenue is concentrated among Loyal Customers and Champions:** These two segments account for approximately 43.3% of customers but generate more than 82% of total revenue.
2. **Loyal Customers need re-engagement:** Their average recency is 265 days, which is relatively high despite their strong historical purchasing behaviour.
3. **Champions are the strongest customer segment:** They have the highest average frequency (8.7 orders), highest average monetary value ($1,884.07), and lowest average recency (31 days) among the established customer segments.
4. **There is a significant customer retention challenge:** Needs Attention, Lost and At Risk together represent 36.04% of customers.
5. **Potential Loyalists offer a growth opportunity:** These customers have purchased recently but need incentives to increase their purchase frequency.

Champions are currently the healthiest segment because they purchase frequently and recently. Loyal Customers generate the highest total revenue but have a concerning average recency of 265 days.

---

## Statistical Insights

- **Chi-Square Test of Independence:** Examined whether initial customer acquisition channel impacts ultimate segment placement.
  - Chi-square (χ²) test: p-value = 2.044 × 10⁻⁶ (Statistically Significant at α = 0.01)
- Channel Findings
   - **Organic Search & Email** bring over 57% of Champions customers.
   - **Organic Search & Paid_social** drive the highest customer acquisition. 
   - **Paid Social** exhibits higher drop-off rates, disproportionately populating **Needs Attention** and **Lost** customers.

![Acuisition Channel](Outputs/segment_by_channel.png)

---

## CRM Action Recommendations

The proposed CRM action plan is designed to address the different purchasing behaviours of all seven customer segments.

1. **Champions** – High Retention
- **Recommended action:** VIP perks, exclusive previews of new product lines and priority customer support.
- Champions are the company's most engaged customers. These customers already demonstrate strong purchasing behaviour. Therefore, the objective should be to retain them rather than rely heavily on discounts.
- VIP benefits and exclusive product previews create a feeling of recognition and encourage continued engagement.
- Introduce a referral programme that rewards Champions for bringing new customers. This can help the business acquire new customers through its most loyal customer base.
- Measure repeat purchase rate and measure whether their AOV increases over 90-day period.

2. **Loyal Customers** - Value Maximization & reactivation
- **Recommended action:** Multi-tier loyalty rewards and personalized category cross-selling.
- Loyal Customers generate the highest total revenue among all segments. Their high historical spending makes them valuable to the company.
- However, their average recency of 265 days is concerning. Despite their historical loyalty, they may be becoming inactive.
- Multi-tier rewards encourage continued purchases, while category cross-selling encourages customers to explore additional product categories.
- Prioritize reactivation messaging alongside loyalty rewards because their high recency suggests a potential retention problem.
- Measure CLV and whether customers begin purchasing from additional product categories.

3. **Potential Loyalist:** - Growth and Nurturing
- **Recommended action:** Post-purchase cross-sell emails and time-sensitive incentives for the third purchase.
- Potential Loyalists have recently purchased but have not established a consistent buying habit. The objective is to develop a purchasing habit.
- Post-purchase cross-sell emails suggests complementary products, encouraging engagement opportunities while an incentive encourages another transaction.
- Use product recommendations based on the customer's previous purchases rather than generic promotional emails.
   
4. **New Customers:** - Activation
- **Recommended Action:** 5-part onboarding welcome email series, introduction to brand values and first-order follow-up.
- Their average frequency is only one order, meaning they have not yet demonstrated repeat purchasing behaviour. The onboarding sequence can build familiarity with the brand and establish trust.  
- A possible 5-part sequence could be:

| Email | Content |	Objective |
| --- | --- | --- |
| 1 | Welcome and brand introduction |	Build awareness |
| 2 |	Brand story and values | Establish trust |
| 3 |	Product recommendations |	Encourage exploration |
| 4 |	Customer reviews and testimonials |	Build confidence |
| 5 |	Personalized second-purchase offer | Drive conversion |

- Track email engagement and website activity to personalize the onboarding journey. Avoid sending all five emails if a customer has already made a second purchase.

5. **At Risk:** - Win-Back
- **Recommended action:** Personalized "We miss you" campaigns with progressive discounts (10% to 20%).
- At Risk customers have previously demonstrated purchasing activity but have not purchased recently. Their average monetary value is relatively high compared with Potential Loyalists and New Customers.
- Therefore, recovering these customers could help the business regain previously established revenue. Discounts provide an incentive to return, but discounts should be used carefully to avoid reducing profitability.

6. **Needs Attention:** - Re-engagement
- **Recommended action:** Informational Content, Price-drop alerts and customer surveys.
- These customers have relatively low purchase frequency and have not purchased recently. Instead of immediately offering discounts, the business should first understand why they stopped purchasing.
- Educational content can help customers understand product benefits, while price-drop alerts can encourage them to revisit products they previously considered. Customer surveys can identify possible reasons for inactivity, such as pricing, product availability or dissatisfaction.
- Measure Email CTR to know how many people click links in marketing emails. Measure how many return to website within 30 days.
- Measure purchase conversion metric to whether website visits eventually lead to transactions.

7. **Lost:** - Sunset and Cleanse
- **Recommended action:** Final reactivation email and suppression of unengaged accounts after 30 days.
- Lost customers have the highest average recency at 495 days. These customers have been inactive for a considerable period. Continuously sending marketing emails to customers who do not engage can waste marketing resources and potentially damage email deliverability.
- A final reactivation campaign followed by suppression of persistently unengaged customers is a reasonable approach.
- Do not automatically suppress every customer after 30 days. These customers have already been inactive for approximately 495 days, so use a final win-back campaign and suppress those who remain unresponsive.
- Differentiate marketing suppression from deleting customer records or removing legally required transactional communications.

| Segment | Strategic Priority | Recommended CRM Action | Primary Success Metric |
| :--- | :--- | :--- | :--- |
| **Champions** | High Retention | VIP perks, exclusive preview access to new product lines, priority customer support | Repeat purchase rate & 90-day AOV |
| **Loyal Customers** | Value Maximization & Reactivation | Multi-tier loyalty rewards, personalized category cross-sell recommendations | Customer Lifetime Value (CLV) & category expansion |
| **Potential Loyalists** | Growth / Nurturing | Post-purchase cross-sell emails, time-sensitive incentive for 3rd purchase | Conversion rate to 3rd order within 60 days |
| **New Customers** | Activation | 5-part onboarding welcome drip series, brand ethos intro, first-order follow-up | Second purchase rate within 30 days |
| **At Risk** | Win-Back | Personalized "We miss you" campaign with progressive discounts (10% $\rightarrow$ 20%) | Reactivation rate (purchase within 45 days) |
| **Needs Attention** | Re-engagement | Educational content, price drop alerts on recently viewed items, survey inquiry | Email CTR & 30-day website revisit rate |
| **Lost** | Sunset / Cleanse | Aggressive liquidation promotion; suppress unengaged accounts after 30 days | Deliverability protection & bounce rate $< 1\%$ |

---
