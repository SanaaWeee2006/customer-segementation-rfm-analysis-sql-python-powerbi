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
