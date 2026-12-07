"""
ISM2411 Capstone Project: Supermarket Sales Analysis
Comprehensive business data analysis using pandas, matplotlib, and seaborn.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Load data
df = pd.read_csv('data/supermarket_sales.csv')
df['Date'] = pd.to_datetime(df['Date'])

print("="*70)
print("SUPERMARKET SALES ANALYSIS - CAPSTONE PROJECT")
print("="*70)
print(f"\nDataset: {len(df)} transactions | {df['Date'].min().date()} to {df['Date'].max().date()}")
print(f"Branches: {', '.join(df['Branch'].unique())}")
print(f"Categories: {', '.join(df['Product_Category'].unique())}")

# ==============================================================================
# QUESTION 1: Which product category drives the most revenue?
# ==============================================================================
print("\n" + "="*70)
print("Q1: REVENUE BY PRODUCT CATEGORY")
print("="*70)

cat_revenue = df.groupby('Product_Category')['Revenue'].agg(['sum', 'count', 'mean']).reset_index()
cat_revenue.columns = ['Category', 'Total_Revenue', 'Transactions', 'Avg_Transaction']
cat_revenue = cat_revenue.sort_values('Total_Revenue', ascending=False)

print(cat_revenue)

plt.figure(figsize=(12, 6))
plt.bar(cat_revenue['Category'], cat_revenue['Total_Revenue'], color='#3b82f6', edgecolor='black')
plt.title('Total Revenue by Product Category', fontsize=14, fontweight='bold')
plt.xlabel('Product Category')
plt.ylabel('Revenue ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('charts/q1_revenue_by_category.png', dpi=150)
plt.show()

top_cat = cat_revenue.iloc[0]
print(f"\n→ FINDING: {top_cat['Category']} generated ${top_cat['Total_Revenue']:,.2f} "
      f"across {int(top_cat['Transactions'])} transactions, {(top_cat['Total_Revenue']/cat_revenue['Total_Revenue'].sum()*100):.1f}% of total revenue.")


# ==============================================================================
# QUESTION 2: Which branch is most profitable?
# ==============================================================================
print("\n" + "="*70)
print("Q2: REVENUE BY BRANCH")
print("="*70)

branch_revenue = df.groupby('Branch')['Revenue'].agg(['sum', 'count', 'mean']).reset_index()
branch_revenue.columns = ['Branch', 'Total_Revenue', 'Transactions', 'Avg_Transaction']
branch_revenue = branch_revenue.sort_values('Total_Revenue', ascending=False)

print(branch_revenue)

plt.figure(figsize=(10, 6))
bars = plt.bar(branch_revenue['Branch'], branch_revenue['Total_Revenue'], color=['#10b981', '#f59e0b', '#ef4444'])
plt.title('Total Revenue by Branch', fontsize=14, fontweight='bold')
plt.xlabel('Branch')
plt.ylabel('Revenue ($)')
for i, (bar, val) in enumerate(zip(bars, branch_revenue['Total_Revenue'])):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(), f'${val:,.0f}', 
             ha='center', va='bottom', fontweight='bold')
plt.tight_layout()
plt.savefig('charts/q2_revenue_by_branch.png', dpi=150)
plt.show()

top_branch = branch_revenue.iloc[0]
avg_branch = branch_revenue['Total_Revenue'].mean()
pct_above = (top_branch['Total_Revenue'] - avg_branch) / avg_branch * 100
print(f"\n→ FINDING: {top_branch['Branch']} is the top performer with ${top_branch['Total_Revenue']:,.2f}, "
      f"which is {pct_above:.1f}% above the branch average of ${avg_branch:,.2f}.")


# ==============================================================================
# QUESTION 3: Do members spend more than non-members?
# ==============================================================================
print("\n" + "="*70)
print("Q3: REVENUE BY CUSTOMER TYPE")
print("="*70)

ctype_revenue = df.groupby('Customer_Type')['Revenue'].agg(['sum', 'count', 'mean']).reset_index()
ctype_revenue.columns = ['Type', 'Total_Revenue', 'Transactions', 'Avg_Transaction']
ctype_revenue = ctype_revenue.sort_values('Total_Revenue', ascending=False)

print(ctype_revenue)

plt.figure(figsize=(10, 6))
bars = plt.bar(ctype_revenue['Type'], ctype_revenue['Total_Revenue'], color=['#8b5cf6', '#06b6d4'])
plt.title('Total Revenue: Members vs Non-Members', fontsize=14, fontweight='bold')
plt.xlabel('Customer Type')
plt.ylabel('Revenue ($)')
for bar, val in zip(bars, ctype_revenue['Total_Revenue']):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(), f'${val:,.0f}', 
             ha='center', va='bottom', fontweight='bold')
plt.tight_layout()
plt.savefig('charts/q3_revenue_by_customer_type.png', dpi=150)
plt.show()

member_avg = df[df['Customer_Type'] == 'Member']['Revenue'].mean()
nonmember_avg = df[df['Customer_Type'] == 'Non-Member']['Revenue'].mean()
diff_pct = (member_avg - nonmember_avg) / nonmember_avg * 100
print(f"\n→ FINDING: Members spend ${member_avg:.2f} per transaction on average, "
      f"while non-members spend ${nonmember_avg:.2f} — a {diff_pct:.1f}% difference. "
      f"{'Members have higher transaction value.' if diff_pct > 0 else 'Non-members have higher transaction value.'}")


# ==============================================================================
# QUESTION 4: How does payment method affect transaction patterns?
# ==============================================================================
print("\n" + "="*70)
print("Q4: REVENUE BY PAYMENT METHOD")
print("="*70)

payment_revenue = df.groupby('Payment_Method')['Revenue'].agg(['sum', 'count', 'mean']).reset_index()
payment_revenue.columns = ['Method', 'Total_Revenue', 'Transactions', 'Avg_Transaction']
payment_revenue = payment_revenue.sort_values('Total_Revenue', ascending=False)

print(payment_revenue)

plt.figure(figsize=(12, 6))
colors = plt.cm.Set3(np.linspace(0, 1, len(payment_revenue)))
plt.bar(payment_revenue['Method'], payment_revenue['Total_Revenue'], color=colors, edgecolor='black')
plt.title('Total Revenue by Payment Method', fontsize=14, fontweight='bold')
plt.xlabel('Payment Method')
plt.ylabel('Revenue ($)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('charts/q4_revenue_by_payment.png', dpi=150)
plt.show()

top_payment = payment_revenue.iloc[0]
print(f"\n→ FINDING: {top_payment['Method']} is the most popular payment method, "
      f"accounting for ${top_payment['Total_Revenue']:,.2f} ({(top_payment['Total_Revenue']/payment_revenue['Total_Revenue'].sum()*100):.1f}% of total revenue) "
      f"across {int(top_payment['Transactions'])} transactions.")


# ==============================================================================
# QUESTION 5: What's the correlation between unit price and quantity sold?
# ==============================================================================
print("\n" + "="*70)
print("Q5: PRICE vs QUANTITY RELATIONSHIP")
print("="*70)

# Bin prices into ranges for grouped analysis
df['Price_Range'] = pd.cut(df['Unit_Price'], bins=[0, 300, 600, 900, 2000], 
                            labels=['$0-300', '$300-600', '$600-900', '$900+'])

price_qty = df.groupby('Price_Range')['Quantity'].agg(['mean', 'count']).reset_index()
price_qty.columns = ['Price_Range', 'Avg_Quantity', 'Transactions']

print(price_qty)

plt.figure(figsize=(10, 6))
plt.bar(price_qty['Price_Range'].astype(str), price_qty['Avg_Quantity'], color='#ec4899', edgecolor='black')
plt.title('Average Quantity Sold by Price Range', fontsize=14, fontweight='bold')
plt.xlabel('Unit Price Range')
plt.ylabel('Average Quantity per Transaction')
plt.tight_layout()
plt.savefig('charts/q5_price_vs_quantity.png', dpi=150)
plt.show()

corr = df['Unit_Price'].corr(df['Quantity'])
print(f"\n→ FINDING: The correlation between unit price and quantity is {corr:.3f}. "
      f"{'Higher-priced items tend to sell in lower quantities.' if corr < 0 else 'No strong price-quantity relationship.'}")


# ==============================================================================
# SUMMARY STATISTICS
# ==============================================================================
print("\n" + "="*70)
print("SUMMARY STATISTICS")
print("="*70)
print(f"Total Revenue: ${df['Revenue'].sum():,.2f}")
print(f"Average Transaction: ${df['Revenue'].mean():,.2f}")
print(f"Median Transaction: ${df['Revenue'].median():,.2f}")
print(f"Highest Transaction: ${df['Revenue'].max():,.2f}")
print(f"Lowest Transaction: ${df['Revenue'].min():,.2f}")
print(f"Total Transactions: {len(df):,}")
print(f"\nRevenue Share:")
for _, row in cat_revenue.iterrows():
    pct = (row['Total_Revenue'] / df['Revenue'].sum()) * 100
    print(f"  {row['Category']}: {pct:.1f}%")

print("\n✓ Analysis complete. All charts saved to charts/ folder.")

