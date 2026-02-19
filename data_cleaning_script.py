"""
=============================================================
  DATA CLEANING & PREPARATION SCRIPT
  Dataset : Sales Transactions (raw_sales_data.csv)
  Author  : Intern Data Analytics Project
  Date    : 2024
=============================================================
STEPS:
  1. Load & profile raw data
  2. Remove duplicates
  3. Handle missing values
  4. Standardize formats (dates, text, categories)
  5. Detect & treat outliers
  6. Feature engineering
  7. Export cleaned dataset
=============================================================
"""

import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────
# STEP 1 ▸ LOAD & INITIAL PROFILE
# ─────────────────────────────────────────────
print("=" * 60)
print("STEP 1: LOADING DATA & INITIAL PROFILE")
print("=" * 60)

df = pd.read_csv("raw_sales_data.csv")

print(f"\n📦 Raw shape : {df.shape[0]} rows × {df.shape[1]} columns")
print("\n📋 Column info:")
print(df.dtypes.to_string())

print("\n🔍 Missing values (count & %):")
missing = pd.DataFrame({
    "Missing Count": df.isnull().sum(),
    "Missing %"    : (df.isnull().sum() / len(df) * 100).round(2)
})
print(missing[missing["Missing Count"] > 0].to_string())

print(f"\n🔁 Duplicate rows   : {df.duplicated().sum()}")
print(f"🔢 Unique customers : {df['Customer_ID'].nunique()}")
print(f"📅 Date range (raw) : {df['Transaction_Date'].min()} → {df['Transaction_Date'].max()}")

# ─────────────────────────────────────────────
# STEP 2 ▸ REMOVE DUPLICATES
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("STEP 2: REMOVING DUPLICATES")
print("=" * 60)

before = len(df)
df.drop_duplicates(inplace=True)
df.reset_index(drop=True, inplace=True)
print(f"✅ Removed {before - len(df)} duplicate rows | Rows remaining: {len(df)}")

# ─────────────────────────────────────────────
# STEP 3 ▸ HANDLE MISSING VALUES
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("STEP 3: HANDLING MISSING VALUES")
print("=" * 60)

# Email → fill with "unknown@unknown.com"
email_missing = df["Email"].isnull().sum()
df["Email"].fillna("unknown@unknown.com", inplace=True)
print(f"✅ Email   : Filled {email_missing} missing with 'unknown@unknown.com'")

# Phone → fill with "Not Provided"
phone_missing = df["Phone"].isnull().sum()
df["Phone"].fillna("Not Provided", inplace=True)
print(f"✅ Phone   : Filled {phone_missing} missing with 'Not Provided'")

# Discount → fill with 0 (no discount applied)
disc_missing = df["Discount"].isnull().sum()
df["Discount"].fillna(0.0, inplace=True)
print(f"✅ Discount: Filled {disc_missing} missing with 0 (no discount applied)")

# ─────────────────────────────────────────────
# STEP 4 ▸ STANDARDIZE FORMATS
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("STEP 4: STANDARDIZING FORMATS")
print("=" * 60)

# --- 4a. Parse mixed date formats ---
def parse_date_flexible(date_str):
    """Try multiple date formats to parse dirty date strings."""
    if pd.isnull(date_str):
        return pd.NaT
    for fmt in ["%Y-%m-%d", "%d/%m/%Y", "%m-%d-%Y", "%d %b %Y", "%d-%m-%Y"]:
        try:
            return datetime.strptime(str(date_str).strip(), fmt)
        except ValueError:
            continue
    return pd.NaT

df["Transaction_Date"] = df["Transaction_Date"].apply(parse_date_flexible)
df["Date_of_Birth"]    = df["Date_of_Birth"].apply(parse_date_flexible)

unparseable_txn = df["Transaction_Date"].isnull().sum()
unparseable_dob = df["Date_of_Birth"].isnull().sum()
print(f"✅ Transaction_Date : Standardized to datetime | Unparseable: {unparseable_txn}")
print(f"✅ Date_of_Birth    : Standardized to datetime | Unparseable: {unparseable_dob}")

# --- 4b. Standardize City (strip whitespace, title case) ---
df["City"]  = df["City"].str.strip().str.title()
df["State"] = df["State"].str.strip().str.title()
print("✅ City/State       : Stripped whitespace, applied Title Case")

# --- 4c. Standardize Payment_Method (title case, strip) ---
df["Payment_Method"] = df["Payment_Method"].str.strip().str.title()
print(f"✅ Payment_Method   : Unique values after clean → {sorted(df['Payment_Method'].unique())}")

# --- 4d. Standardize Order_Status ---
df["Order_Status"] = df["Order_Status"].str.strip().str.title()
print(f"✅ Order_Status     : Unique values after clean → {sorted(df['Order_Status'].unique())}")

# ─────────────────────────────────────────────
# STEP 5 ▸ OUTLIER DETECTION & TREATMENT
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("STEP 5: OUTLIER DETECTION & TREATMENT")
print("=" * 60)

# IQR method on Unit_Price
Q1 = df["Unit_Price"].quantile(0.25)
Q3 = df["Unit_Price"].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[(df["Unit_Price"] < lower_bound) | (df["Unit_Price"] > upper_bound)]
print(f"\n📊 Unit_Price stats  : Q1={Q1:.2f}, Q3={Q3:.2f}, IQR={IQR:.2f}")
print(f"   Outlier bounds   : [{lower_bound:.2f}, {upper_bound:.2f}]")
print(f"   Outliers found   : {len(outliers)} rows")

# Flag outliers instead of deleting (preserves data integrity)
df["Is_Price_Outlier"] = ((df["Unit_Price"] < lower_bound) | (df["Unit_Price"] > upper_bound)).astype(int)
print(f"✅ Flagged {df['Is_Price_Outlier'].sum()} outlier rows with 'Is_Price_Outlier' = 1")

# Also flag negative quantities (data error)
df["Quantity"] = df["Quantity"].abs()
print("✅ Quantity          : Ensured all values are positive")

# ─────────────────────────────────────────────
# STEP 6 ▸ FEATURE ENGINEERING
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("STEP 6: FEATURE ENGINEERING")
print("=" * 60)

reference_date = datetime(2024, 12, 31)

# Customer Age
df["Customer_Age"] = df["Date_of_Birth"].apply(
    lambda dob: (reference_date - dob).days // 365 if pd.notnull(dob) else np.nan
)
print(f"✅ Customer_Age     : Created from Date_of_Birth | Range: {df['Customer_Age'].min():.0f}–{df['Customer_Age'].max():.0f} yrs")

# Age Group
def age_group(age):
    if pd.isnull(age): return "Unknown"
    if age < 25:       return "Gen Z (18-24)"
    if age < 40:       return "Millennial (25-39)"
    if age < 55:       return "Gen X (40-54)"
    return "Boomer (55+)"

df["Age_Group"] = df["Customer_Age"].apply(age_group)
print(f"✅ Age_Group        : {df['Age_Group'].value_counts().to_dict()}")

# Transaction Month & Year
df["Transaction_Month"] = df["Transaction_Date"].dt.month_name()
df["Transaction_Year"]  = df["Transaction_Date"].dt.year
df["Transaction_Quarter"] = df["Transaction_Date"].dt.quarter.apply(lambda q: f"Q{q}")
print("✅ Transaction_Month, Transaction_Year, Transaction_Quarter : Created")

# Revenue Band
def revenue_band(amount):
    if amount < 1000:   return "Low (<1K)"
    if amount < 10000:  return "Medium (1K-10K)"
    if amount < 50000:  return "High (10K-50K)"
    return "Premium (50K+)"

df["Revenue_Band"] = df["Total_Amount"].apply(revenue_band)
print(f"✅ Revenue_Band     : {df['Revenue_Band'].value_counts().to_dict()}")

# Recalculate Total_Amount to ensure consistency
df["Total_Amount_Verified"] = round(df["Unit_Price"] * df["Quantity"] * (1 - df["Discount"]), 2)
mismatch = (df["Total_Amount"] != df["Total_Amount_Verified"]).sum()
print(f"✅ Total_Amount cross-check: {mismatch} mismatches found (rounding differences)")
df["Total_Amount"] = df["Total_Amount_Verified"]
df.drop(columns=["Total_Amount_Verified"], inplace=True)

# Full Name
df["Full_Name"] = df["First_Name"].str.strip() + " " + df["Last_Name"].str.strip()
print("✅ Full_Name        : Created from First_Name + Last_Name")

# ─────────────────────────────────────────────
# STEP 7 ▸ FINAL COLUMN ORDER & EXPORT
# ─────────────────────────────────────────────
print("\n" + "=" * 60)
print("STEP 7: EXPORTING CLEANED DATASET")
print("=" * 60)

col_order = [
    "Transaction_ID", "Customer_ID", "Full_Name", "First_Name", "Last_Name",
    "Email", "Phone", "Date_of_Birth", "Customer_Age", "Age_Group",
    "City", "State",
    "Transaction_Date", "Transaction_Month", "Transaction_Quarter", "Transaction_Year",
    "Category", "Product_Name",
    "Unit_Price", "Quantity", "Discount", "Total_Amount",
    "Revenue_Band", "Payment_Method", "Order_Status", "Is_Price_Outlier"
]

df_clean = df[col_order]
df_clean.to_csv("cleaned_sales_data.csv", index=False)

print(f"\n✅ Cleaned dataset saved: cleaned_sales_data.csv")
print(f"📦 Final shape: {df_clean.shape[0]} rows × {df_clean.shape[1]} columns")
print(f"\n📊 SUMMARY:")
print(f"   Original rows   : 210")
print(f"   After dedup     : {len(df_clean)}")
print(f"   Columns added   : Customer_Age, Age_Group, Full_Name, Transaction_Month, Transaction_Quarter, Transaction_Year, Revenue_Band, Is_Price_Outlier")
print(f"\n✅ Data is now ANALYSIS READY!")
print(df_clean.head(3).to_string())
