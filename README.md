# Data-Cleaning-Project-Apexplanet

# 🧹 Data Cleaning & Preparation — Internship Project

> **Week 1 Deliverable:** Acquire, clean, and prepare a raw sales dataset for analysis.  
> **Tech Stack:** Python · Pandas · NumPy  
> **Dataset:** Sales Transactions (200 records, 26 columns after cleaning)

---

## 📌 Project Overview

This project demonstrates the critical first step of any data analytics workflow — **data wrangling**. A raw, messy sales transactions dataset was taken through a full cleaning and preparation pipeline, resulting in an analysis-ready dataset with engineered features and full documentation.

The project covers:
- Writing a **Data Dictionary** to document every variable
- **Profiling** the raw data to identify quality issues
- Writing a **Python cleaning script** to fix all issues systematically
- **Feature engineering** to create business-relevant derived columns
- Exporting a final **cleaned dataset** ready for dashboards or ML models

---

## 📂 Repository Structure

```
📦 data-cleaning-project/
│
├── 📁 data/
│   ├── 📁 raw/
│   │   └── raw_sales_data.csv          ← Original messy dataset (210 rows, 18 cols)
│   └── 📁 cleaned/
│       └── cleaned_sales_data.csv      ← Final analysis-ready dataset (200 rows, 26 cols)
│
├── 📁 scripts/
│   └── data_cleaning_script.py         ← Full Python/Pandas cleaning pipeline
│
├── 📁 docs/
│   └── data_dictionary.md              ← Variable definitions, types & business relevance
│
└── README.md                           ← You are here
```

---

## 🔍 Data Issues Found in Raw Dataset

| # | Issue | Column(s) | Scale |
|---|-------|-----------|-------|
| 1 | Missing values | Email, Phone, Discount | ~10% each |
| 2 | Duplicate rows | All columns | 10 rows |
| 3 | Mixed date formats (4 formats) | Transaction_Date, Date_of_Birth | All rows |
| 4 | Inconsistent casing & whitespace | City, Payment_Method, Order_Status | ~40% of rows |
| 5 | Price outliers | Unit_Price | 2 rows |
| 6 | Total amount miscalculations | Total_Amount | 21 rows |

---

## 🛠️ Cleaning Steps (Script Walkthrough)

The script `data_cleaning_script.py` follows 7 structured steps:

```
STEP 1 → Load & Profile         (shape, dtypes, missing %, duplicates)
STEP 2 → Remove Duplicates      (10 exact duplicate rows dropped)
STEP 3 → Handle Missing Values  (Email → placeholder, Discount → 0)
STEP 4 → Standardize Formats    (dates, casing, payment/status labels)
STEP 5 → Outlier Detection      (IQR method → flag, not delete)
STEP 6 → Feature Engineering    (Age, Age Group, Quarter, Revenue Band...)
STEP 7 → Export Cleaned Dataset (cleaned_sales_data.csv)
```

---

## ⚙️ Feature Engineering — New Columns Created

| New Column | Logic | Purpose |
|------------|-------|---------|
| `Customer_Age` | `(2024-12-31 − Date_of_Birth) ÷ 365` | Age-based segmentation |
| `Age_Group` | Gen Z / Millennial / Gen X / Boomer | Generational marketing |
| `Transaction_Month` | Extracted from Transaction_Date | Monthly trend analysis |
| `Transaction_Quarter` | Q1 / Q2 / Q3 / Q4 | Quarterly reporting |
| `Transaction_Year` | Extracted from Transaction_Date | Year-over-year comparison |
| `Revenue_Band` | Low / Medium / High / Premium | Customer value tiering |
| `Full_Name` | First_Name + Last_Name | Display & CRM use |
| `Is_Price_Outlier` | IQR-based binary flag (0 or 1) | Anomaly tracking |

---

## 📊 Before vs After Snapshot

| Metric | Raw Data | Cleaned Data |
|--------|----------|--------------|
| Rows | 210 | 200 |
| Columns | 18 | 26 |
| Duplicate rows | 10 | 0 |
| Missing values | 58 cells | 0 |
| Date formats | 4 different | 1 standard (YYYY-MM-DD) |
| Payment method variants | 10 | 5 |
| Order status variants | 7 | 4 |
| Engineered features | 0 | 8 |

---

## 🚀 How to Run

### Prerequisites
```bash
pip install pandas numpy
```

### Steps
```bash
# 1. Clone the repository
git clone https://github.com/your-username/data-cleaning-project.git
cd data-cleaning-project

# 2. Run the cleaning script
python scripts/data_cleaning_script.py

# 3. Find your output at:
#    data/cleaned/cleaned_sales_data.csv
```

> **Note:** Make sure `raw_sales_data.csv` is in the same directory as the script when running, or update the file path at the top of the script.

---

## 📖 Data Dictionary

See [`docs/data_dictionary.md`](docs/data_dictionary.md) for full documentation of all 26 columns including:
- Data type
- Example values
- Business relevance
- How missing values were handled

---

## 🎥 LinkedIn Walkthrough

A 3–5 minute video walkthrough of this project is available on LinkedIn, covering:
1. What the raw data looked like and the issues found
2. How the cleaning script works step by step
3. Feature engineering decisions and why they matter
4. Final dataset overview

🔗 **

---

## 💡 Key Learnings

- **Never delete outliers blindly** — flagging preserves data for audit and review
- **Missing value strategy depends on business context** — Discount = 0 means "no discount applied", not "data unknown"
- **Date parsing is harder than it looks** — always handle multiple formats explicitly
- **Feature engineering adds more value than cleaning** — the 8 new columns enable analysis that wasn't possible before

---

## 👤 Author

**[Yash Chavan]**  
Data Analytics Intern  
📧 yashchavanpatil1@gmail.com 
🔗 [LinkedIn]([https://linkedin.com/in/your-profile](https://www.linkedin.com/in/yash-chavan-755865324/)) · [GitHub](https://github.com/your-username](https://github.com/yashchavan5))

---

*This project is part of a structured data analytics internship program.*
