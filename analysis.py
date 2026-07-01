import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data.csv")

# Basic info
print("\n--- Expense Dataset Preview ---")
print(df.head())

# Total spending
total_spend = df["Amount"].sum()
print("\nTotal Spending:", total_spend)

# Category-wise spending
category_sum = df.groupby("Category")["Amount"].sum()
print("\nCategory-wise Spending:")
print(category_sum)

# Payment mode analysis
payment_mode = df.groupby("Payment_Mode")["Amount"].sum()
print("\nPayment Mode Analysis:")
print(payment_mode)

# Visualization 1: Category spending
plt.figure()
category_sum.plot(kind="bar")
plt.title("Category-wise Spending")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.tight_layout()
plt.show()

# Visualization 2: Payment mode pie chart
plt.figure()
payment_mode.plot(kind="pie", autopct="%1.1f%%")
plt.title("Payment Mode Distribution")
plt.ylabel("")
plt.tight_layout()
plt.show()