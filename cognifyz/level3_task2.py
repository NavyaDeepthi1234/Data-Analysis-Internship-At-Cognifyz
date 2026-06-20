#task-2
# TASK 2: VOTES ANALYSIS

import pandas as pd
import matplotlib.pyplot as plt
# Load Dataset
df = pd.read_excel("d:\\cognifyz\\dataset.xlsx")
# PART 1: Restaurant with Highest & Lowest Votes
# Highest voted restaurant
highest_votes = df.loc[df['Votes'].idxmax()]
print("Restaurant with Highest Votes:")
print(highest_votes[['Cuisines', 'Votes', 'Aggregate rating']])
# Lowest voted restaurant
lowest_votes = df.loc[df['Votes'].idxmin()]
print("\nRestaurant with Lowest Votes:")
print(lowest_votes[['Cuisines', 'Votes', 'Aggregate rating']])
# PART 2: Correlation between Votes & Rating
correlation = df['Votes'].corr(df['Aggregate rating'])
print("\nCorrelation between Votes and Aggregate Rating:", correlation)
# PART 3: Votes vs Rating Scatter Plot
plt.scatter(df['Votes'], df['Aggregate rating'])
plt.xlabel("Votes")
plt.ylabel("Aggregate Rating")
plt.title("Votes vs Aggregate Rating")
plt.show()
