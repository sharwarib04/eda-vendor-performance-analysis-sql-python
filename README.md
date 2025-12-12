## 📈 Vendor Performance Analysis - Retail Inventory & Sales

Analyzing vendor efficiency and profitability to support strategic purchasing and inventory decisions using **SQL** and **Python**.

---

## 🧭 Table of Contents
* [Overview](#overview)
* [Business Problem](#business-problem)
* [Dataset](#dataset)
* [Tools & Technologies](#tools--technologies)
* [Project Structure](#project-structure)
* [Data Cleaning & Preparation](#data-cleaning--preparation)
* [Exploratory Data Analysis (EDA)](#exploratory-data-analysis-eda)
* [Research Questions & Key Findings](#research-questions--key-findings)
* [Final Recommendations](#final-recommendations)
* [Author & Contact](#author--contact)

---

## ✨ Overview

This project evaluates **vendor performance** and **retail inventory dynamics** to drive strategic insights for purchasing, pricing, and inventory optimization. A complete data pipeline was built using **SQL** for ETL (Extract, Transform, Load) and **Python** for comprehensive analysis.

---

## 🎯 Business Problem

Effective inventory and sales management are critical in the retail sector. This project aims to:

* Identify **underperforming brands** needing pricing or promotional adjustments.
* Determine **vendor contributions** to overall sales and profits.
* Analyze the **cost-benefit of bulk purchasing** strategies.
* Statistically validate differences in **vendor profitability**.

---

## 📁 Dataset

* Multiple **CSV files** located in the `/data/` folder (sales, vendors, inventory).
* A **summary table** created from ingested data and used for the primary analysis.

---

## 🛠️ Tools & Technologies

| Category | Tools Used |
| :--- | :--- |
| **Database** | **SQL** (Common Table Expressions, Joins, Filtering) |
| **Analysis** | **Python** (Pandas, Matplotlib, Seaborn, SciPy) |
| **Version Control** | **GitHub** |

---

## 🏗️ Project Structure

```

vendor-performance-analysis/
├── README.md
├── notebooks/                       \# Jupyter notebooks
│   ├── exploratory\_data\_analysis.ipynb
│   └── vendor\_performance\_analysis.ipynb
└── scripts/                         \# Python scripts for ingestion and processing
├── ingestion\_db.py
└── get\_vendor\_summary.py

```

---

## 🧹 Data Cleaning & Preparation

Key steps involved:

* **Filtering:** Removed transactions where:
    * `Gross profit` $\le 0$
    * `Profit margin` $\le 0$
    * `Sales Quantity` $= 0$
* **Feature Engineering:** Created summary tables with **vendor-level metrics**.
* **Transformation:** Converted data types, handled outliers, and merged lookup tables.

---

## 📊 Exploratory Data Analysis (EDA)

Initial analysis revealed data quality issues and key characteristics:

* **Negative or Zero Values Detected:**
    * `Gross profit`: Minimum **-52,002.78** (indicating significant loss-making sales).
    * `Profit margin`: Minimum **-inf** (due to sales at zero or below cost).
    * **Unsold inventory** detected, indicating slow-moving stock.
* **Outliers Identified:**
    * High freight costs (up to **257K**).
    * Large purchase/actual prices.
* **Correlation Analysis:**
    * Found a **weak correlation** between purchase price and profit.

---

## 🔍 Research Questions & Key Findings

| Research Area | Key Finding | Actionable Insight |
| :--- | :--- | :--- |
| **Brands for Promotion** | **198** brands with **low sales** but **high profit margins**. | Target these brands for strategic promotions to boost volume. |
| **Top Vendor Reliance** | Top 10 vendors account for **65.69% of total purchases**. | High risk of **over-reliance** on a small vendor base. |
| **Bulk Purchasing Impact** | Found **72% cost saving** per unit in large orders. | Confirms the financial benefit of optimizing bulk order strategies. |
| **Inventory Turnover** | **\$2.71M** worth of **unsold inventory** detected. | Requires immediate action to liquidate slow-moving assets. |

---

## ✅ Final Recommendations

1.  **Diversify Vendor Base:** Reduce business risk by actively seeking and onboarding new vendors to lower the $\text{65.69%}$ reliance on the top 10.
2.  **Optimize Bulk Order Strategies:** Systematically implement purchasing based on the identified **72% cost savings** from bulk orders.
3.  **Reprice/Promote Slow Movers:** Strategically reprice or promote the **198 identified high-margin, low-sale brands** to stimulate demand.
4.  **Clear Unsold Inventory:** Develop a strategy to clear the **\$2.71M** in unsold inventory.
5.  **Improve Marketing:** Focus marketing efforts on products from underperforming vendors to improve their sales contribution.

---

## 👤 Author & Contact

**Author:** **Sharwari Bhosale**

* **Email:** [Email](mailto:sharwaribhosale29@gmail.com)
* **LinkedIn:** [LinkedIn](https://www.linkedin.com/in/sharwari-bhosale-51678316b/)
```