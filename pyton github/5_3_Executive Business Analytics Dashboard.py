
import matplotlib.pyplot as plt

months = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]

revenue = [
    120, 135, 128, 150, 160, 172,
    168, 180, 195, 205, 215, 230
]

expenses = [
    80, 85, 82, 95, 100, 108,
    105, 112, 120, 125, 130, 138
]

ad_spend = [
    10, 12, 11, 14, 15, 17,
    16, 18, 20, 21, 23, 25
]

profit = [
    r - e for r, e in zip(revenue, expenses)
]

categories = [
    "Electronics", "Clothing", "Food", "Home"
]

category_sales = [420, 310, 260, 190]

order_values = [
    250, 300, 450, 500, 650, 700,
    750, 800, 900, 950, 1100, 1200,
    1300, 1450, 1600, 1750, 1900,
    2100, 2300, 2500, 2800, 3000
]

fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# LINE PLOT

axes[0, 0].plot(
    months, revenue, marker="o", label="Revenue"
)

axes[0, 0].plot(
    months, expenses, marker="s", label="Expenses"
)

axes[0, 0].set_title("Monthly Revenue vs Expenses")
axes[0, 0].set_ylabel("Amount (Thousands)")
axes[0, 0].legend()
axes[0, 0].grid(True, alpha=0.3)

# SCATTER PLOT

axes[0, 1].scatter(
    ad_spend, profit, label="Monthly Profit"
)

axes[0, 1].set_title("Advertising Spend vs Profit")
axes[0, 1].set_xlabel("Advertising Spend")
axes[0, 1].set_ylabel("Profit")
axes[0, 1].legend()
axes[0, 1].grid(True, alpha=0.3)

# BAR CHART

axes[1, 0].bar(
    categories, category_sales, label="Sales"
)

axes[1, 0].set_title("Category-wise Sales")
axes[1, 0].set_ylabel("Sales (Thousands)")
axes[1, 0].legend()

# HISTOGRAM

axes[1, 1].hist(
    order_values,
    bins=8,
    edgecolor="black",
    label="Orders"
)

axes[1, 1].set_title("Order Value Distribution")
axes[1, 1].set_xlabel("Order Value")
axes[1, 1].set_ylabel("Frequency")
axes[1, 1].legend()

fig.suptitle(
    "Executive Business Analytics Dashboard",
    fontsize=16
)

fig.tight_layout()

fig.savefig("dashboard.png", dpi=300)

plt.show()
