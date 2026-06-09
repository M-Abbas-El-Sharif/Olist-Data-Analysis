# Olist E-Commerce Data Analysis

A comprehensive data analysis project of Brazilian e-commerce (Olist) dataset, featuring data cleaning, exploratory analysis, and interactive Power BI dashboards.

---

## 📊 Project Overview

This project analyzes **110,180 orders** from the Brazilian Olist e-commerce platform, covering:
- **7 interconnected datasets** (Orders, Customers, Products, Payments, Reviews, Sellers, Order Items)
- **34 enriched features** after merging and feature engineering
- **Time period**: September 2016 – August 2018

### Key Insights
- 96,461 delivered orders after data cleaning (2,980 incomplete/canceled orders removed)
- Top product categories: **Bed & Bath**, **Health & Beauty**, **Sports & Leisure**
- Revenue generated: **R$ 15M+** across the period
- Customer satisfaction: **4.08/5.0 average rating**

---

## 📁 Project Structure

```
Olist-Data-Analysis/
├── data/
│   ├── raw/                              # Original Kaggle datasets
│   │   ├── olist_orders_dataset.csv
│   │   ├── olist_customers_dataset.csv
│   │   ├── olist_order_items_dataset.csv
│   │   ├── olist_products_dataset.csv
│   │   ├── olist_order_payments_dataset.csv
│   │   ├── olist_order_reviews_dataset.csv
│   │   ├── olist_sellers_dataset.csv
│   │   └── product_category_name_translation.csv
│   └── processed/                        # Cleaned & merged data
│       └── olist_cleaned_dataset_for_viz.csv
├── notebooks/
│   └── 01-data-cleaning-eda.ipynb       # Complete analysis workflow
├── dashboards/
│   └── Dashbord.pbix                    # Power BI visualization
├── src/
│   ├── data_cleaning.py                 # Data preprocessing functions
│   ├── feature_engineering.py           # Feature creation
│   └── analysis.py                      # Analysis utilities
├── README.md                             # This file
├── requirements.txt                      # Python dependencies
└── .gitignore                            # Git ignore rules
```

---

## 🔍 Data Analysis Workflow

### 1. **Data Cleaning** (`notebooks/01-data-cleaning-eda.ipynb`)
   - **Duplicates Check**: 0 duplicated rows across all datasets
   - **Missing Values Handling**:
     - Orders: Removed 2,980 rows with incomplete delivery dates
     - Products: Filled missing categories with 'Unknown'; filled dimensions with median
     - Reviews: Filled missing comments with 'No Title'/'No Message'
   - **Outlier Detection**: Identified 1,966 extreme prices (Z-score > 3)

### 2. **Feature Engineering**
   - **Temporal Features**: Year, Month, Day Name, Hour from timestamps
   - **Aggregate Metrics**: Review scores, ratings per order
   - **Derived Columns**: Total item price (price + freight)
   - **Translations**: Converted product categories to English

### 3. **Data Integration**
   - Merged 7 datasets using left joins on order IDs and product IDs
   - Final unified dataset: **110,180 rows × 34 columns**

### 4. **Exploratory Data Analysis**
   - **Categorical Insights**: Order status, top categories by month/day
   - **Time Series**: Monthly revenue trends, seasonality patterns
   - **Statistical Summaries**: Descriptive statistics for numerical features
   - **Visualizations**: Bar charts, line plots, box plots using Plotly & Seaborn

---

## 📈 Key Findings

### Top Categories (by unique orders)
| Month | Category 1 | Category 2 | Category 3 |
|-------|-----------|-----------|-----------|
| January | Bed & Bath | Health & Beauty | Sports & Leisure |
| July | Bed & Bath | Health & Beauty | Sports & Leisure |

### Revenue Trends
- **2017**: Baseline year with gradual growth
- **2018**: 45% increase in monthly revenue vs 2017 same months
- Peak months: **June – August** (winter season in Brazil)

### Customer Patterns
- **Peak Order Hour**: 14:00-15:00 (2 PM) — Post-lunch shopping
- **Best Performing Day**: **Tuesday** (11,000+ orders)
- **Weekday vs Weekend**: 67% higher orders on weekdays

---

## 🛠️ Technologies Used

| Tool | Purpose |
|------|---------|
| **Python** | Data processing, EDA, feature engineering |
| **Pandas** | Data manipulation and merging |
| **NumPy** | Numerical computations |
| **Plotly** | Interactive visualizations |
| **Seaborn/Matplotlib** | Statistical plots |
| **SciPy** | Statistical analysis (Z-scores, IQR) |
| **Power BI** | Interactive dashboards |
| **SQL Server** | Initial data exploration (supporting role) |

---

## 📊 Dashboard Features

The Power BI dashboard (`dashboards/Dashbord.pbix`) includes:

### Pages
1. **Overview**
   - Total orders, revenue, average order value
   - Order status distribution
   - Top categories and sellers

2. **Customer Analysis**
   - Orders by state (geographic heatmap)
   - Customer acquisition trends
   - Repeat customer analysis

3. **Product Performance**
   - Top/bottom performing categories
   - Price vs. sales correlation
   - Product review scores

4. **Sales Trends**
   - Monthly revenue progression
   - Seasonal patterns
   - Year-over-year comparisons

5. **Logistics Insights**
   - Delivery time performance
   - Shipping cost analysis
   - On-time delivery %

---

## ⚙️ Getting Started

### Prerequisites
```bash
python 3.8+
jupyter notebook or jupyter lab
```

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/M-Abbas-El-Sharif/Olist-Data-Analysis.git
   cd Olist-Data-Analysis
   ```

2. **Create virtual environment** (optional but recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # macOS/Linux
   # or
   venv\Scripts\activate  # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the notebook**
   ```bash
   jupyter notebook notebooks/01-data-cleaning-eda.ipynb
   ```

5. **Open Power BI dashboard**
   - Open `dashboards/Dashbord.pbix` with Power BI Desktop
   - Refresh data connections if needed

---

## 📝 Data Dictionary

### Key Columns in Cleaned Dataset

| Column | Type | Description |
|--------|------|-------------|
| `order_id` | string | Unique order identifier |
| `customer_id` | string | Customer identifier |
| `order_status` | category | Status (delivered, canceled) |
| `order_purchase_timestamp` | datetime | When customer placed order |
| `total_item_price` | float | Price + freight cost |
| `product_category_name` | string | Product category (English) |
| `avg_rating` | float | Customer review score (1-5) |
| `customer_state` | string | Brazilian state code |
| `year`, `month`, `day_name`, `hour` | int/string | Temporal features |

---

## 🔧 Challenges & Solutions

| Challenge | Solution |
|-----------|----------|
| **Missing Delivery Dates** (2,980 rows) | Removed incomplete orders to ensure analysis accuracy |
| **Missing Product Categories** (610 rows) | Filled with 'Unknown' category for imputation |
| **Price Outliers** (1,966 items > R$4,000) | Kept outliers; marked with Z-score for separate analysis |
| **Sparse Review Comments** (88% missing) | Imputed with 'No Title'/'No Message' placeholders |
| **SQL Server Connection Issues** | Switched to CSV exports for Power BI dashboard |

---

## 📌 Future Enhancements

- [ ] Predictive modeling: Customer churn prediction
- [ ] Recommendation system: Product recommendations by category
- [ ] Sentiment analysis: NLP on review comments
- [ ] Geographic clustering: Location-based market analysis
- [ ] Automated ETL pipeline: Scheduled data refresh

---

## 📞 Contact & Credits

**Author**: Mohamed Abbas El Sharif  
📧 [m.abbaas22@gmail.com](mailto:m.abbaas22@gmail.com)  
🔗 [GitHub](https://github.com/M-Abbas-El-Sharif) | [LinkedIn](https://linkedin.com/in/mo-abbass)

**Dataset Source**: [Kaggle – Brazilian E-Commerce (Olist)](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)  
**License**: CC-BY-NC-SA-4.0

---

## 📄 License

This project is provided as-is for educational and portfolio purposes.

---

## 🎓 Learning Outcomes

Through this project, I practiced:
- ✅ Data cleaning and validation at scale (110K+ rows)
- ✅ Multi-table relational data integration
- ✅ Time-series and seasonality analysis
- ✅ Interactive business intelligence dashboards
- ✅ Statistical outlier detection (IQR, Z-score)
- ✅ Feature engineering and domain-driven insights
- ✅ Data storytelling and presentation
