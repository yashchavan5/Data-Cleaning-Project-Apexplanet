# 📖 Data Dictionary — Sales Transactions Dataset

**Project:** Intern Data Analytics — Week 1: Data Cleaning & Preparation  
**Dataset:** `cleaned_sales_data.csv`  
**Last Updated:** 2024  
**Total Columns:** 26 (18 original + 8 engineered)

---

## 🗂️ Table of Contents
1. [Identifier Fields](#1-identifier-fields)
2. [Customer Information](#2-customer-information)
3. [Transaction Details](#3-transaction-details)
4. [Product & Financial](#4-product--financial)
5. [Engineered Features](#5-engineered-features)
6. [Data Quality Flags](#6-data-quality-flags)

---

## 1. Identifier Fields

| Column | Data Type | Example | Description | Business Relevance |
|--------|-----------|---------|-------------|-------------------|
| `Transaction_ID` | String | TXN10000 | Unique identifier for each sales transaction | Primary key for transaction-level analysis |
| `Customer_ID` | String | CUST1179 | Unique identifier for each customer | Links transactions to customer; enables customer-level aggregation |

---

## 2. Customer Information

| Column | Data Type | Example | Description | Business Relevance | Missing Value Treatment |
|--------|-----------|---------|-------------|-------------------|------------------------|
| `Full_Name` | String | John Gupta | Concatenated first + last name | Display purposes; not used for analysis | Derived from First_Name + Last_Name |
| `First_Name` | String | John | Customer's first name | Personalization | None observed |
| `Last_Name` | String | Gupta | Customer's last name | Personalization | None observed |
| `Email` | String | john.gupta@gmail.com | Customer email address | Marketing campaigns, CRM linking | Filled with `unknown@unknown.com` (~9.5% missing) |
| `Phone` | String | +91-8585650756 | Customer phone number | Customer service, outreach | Filled with `Not Provided` (~9% missing) |
| `Date_of_Birth` | Date | 1994-06-19 | Customer's date of birth (YYYY-MM-DD after cleaning) | Age calculation, demographic segmentation | None after standardization |
| `City` | String | Mumbai | Customer's city | Geographic segmentation, regional performance | Standardized to Title Case |
| `State` | String | Maharashtra | Customer's state/province | Regional sales analysis | Derived from City mapping |

---

## 3. Transaction Details

| Column | Data Type | Example | Description | Business Relevance | Notes |
|--------|-----------|---------|-------------|-------------------|-------|
| `Transaction_Date` | Date | 2023-03-31 | Date the transaction occurred (YYYY-MM-DD after cleaning) | Time-series analysis, seasonality | Standardized from 4 different raw formats |
| `Transaction_Month` | String | March | Month name of transaction | Monthly trend reporting | Engineered from Transaction_Date |
| `Transaction_Quarter` | String | Q1 | Fiscal quarter (Q1–Q4) | Quarterly business reviews | Engineered from Transaction_Date |
| `Transaction_Year` | Integer | 2023 | Year of transaction | Year-over-year comparison | Engineered from Transaction_Date |
| `Payment_Method` | String | Net Banking | Payment mode used by customer | Payment preference analysis, checkout optimization | Standardized from 10 variants to 5 clean values |
| `Order_Status` | String | Delivered | Current status of the order | Fulfillment rate, return rate KPIs | Standardized from 7 variants to 4 clean values |

---

## 4. Product & Financial

| Column | Data Type | Example | Description | Business Relevance | Missing Value Treatment |
|--------|-----------|---------|-------------|-------------------|------------------------|
| `Category` | String | Sports | Product category (8 categories) | Category-level sales analysis, inventory planning | None |
| `Product_Name` | String | Football | Name of the product sold | SKU-level analysis | None |
| `Unit_Price` | Float | 11199.38 | Price per unit in INR (₹) | Revenue analysis, pricing strategy | None (outliers flagged) |
| `Quantity` | Integer | 2 | Number of units purchased | Volume analysis, inventory | None |
| `Discount` | Float | 0.28 | Discount applied as a proportion (0 = no discount, 0.4 = 40%) | Discount effectiveness analysis | Filled with `0.0` when missing (~10% missing) |
| `Total_Amount` | Float | 81977.25 | Final transaction value in INR: `Unit_Price × Quantity × (1 − Discount)` | Revenue KPI, GMV calculation | Recalculated for consistency |

---

## 5. Engineered Features

| Column | Data Type | Example | Formula / Logic | Business Relevance |
|--------|-----------|---------|----------------|-------------------|
| `Customer_Age` | Integer | 30 | `(2024-12-31 − Date_of_Birth) ÷ 365` | Age-based segmentation and targeting |
| `Age_Group` | String | Millennial (25-39) | Gen Z: 18–24 \| Millennial: 25–39 \| Gen X: 40–54 \| Boomer: 55+ | Demographic marketing, generational spending patterns |
| `Revenue_Band` | String | High (10K-50K) | Low: <1K \| Medium: 1K–10K \| High: 10K–50K \| Premium: 50K+ | Customer value segmentation, tier-based offers |

---

## 6. Data Quality Flags

| Column | Data Type | Values | Description | Business Relevance |
|--------|-----------|--------|-------------|-------------------|
| `Is_Price_Outlier` | Integer (Binary) | 0 or 1 | IQR-based flag: 1 = Unit_Price outside [Q1 − 1.5×IQR, Q3 + 1.5×IQR] | Anomaly detection; rows to verify before revenue reporting |

---

## 📊 Dataset Summary Statistics

| Metric | Value |
|--------|-------|
| Total Rows (raw) | 210 |
| Total Rows (after deduplication) | 200 |
| Total Columns (raw) | 18 |
| Total Columns (cleaned) | 26 |
| Duplicate rows removed | 10 |
| Missing Email values handled | ~19 rows |
| Missing Phone values handled | ~18 rows |
| Missing Discount values handled | ~19 rows |
| Price outliers flagged | 2 rows |
| Date format variants normalized | 4 formats → 1 standard |
| Payment method variants normalized | 10 variants → 5 clean values |
| Order status variants normalized | 7 variants → 4 clean values |

---

## 🧹 Data Issues Found & Resolved

| # | Issue | Column(s) Affected | Resolution |
|---|-------|-------------------|-----------|
| 1 | **Missing values** | Email, Phone, Discount | Imputed with business-appropriate defaults |
| 2 | **Duplicate rows** | All columns | Removed 10 exact duplicates |
| 3 | **Mixed date formats** | Transaction_Date, Date_of_Birth | Parsed all 4 formats; standardized to YYYY-MM-DD |
| 4 | **Inconsistent casing** | City, Payment_Method, Order_Status | Applied `.str.strip().str.title()` |
| 5 | **Price outliers** | Unit_Price | Flagged via IQR; not removed to preserve audit trail |
| 6 | **Total Amount inconsistency** | Total_Amount | Recalculated using formula for 21 mismatched rows |

---

*Dictionary generated as part of the Data Cleaning Internship Project.*
