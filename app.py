import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales_data.csv")

# Print data
print(df)

# Plot sales chart
plt.plot(df["Month"], df["Sales"], marker='o')

# Chart title
plt.title("Monthly Sales Analysis")

# Labels
plt.xlabel("Month")
plt.ylabel("Sales")

# Save chart
plt.savefig("sales_chart.png")

# Show chart
plt.show()

print("Sales chart created successfully")