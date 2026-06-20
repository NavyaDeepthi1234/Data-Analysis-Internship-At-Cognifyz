#task-1
import pandas as pd
import matplotlib.pyplot as plt
# Load dataset
df = pd.read_excel("d:\\cognifyz\\dataset.xlsx")
# 1. Common Positive & Negative Word
positive_reviews = df[df['Aggregate rating'] >= 4]['Rating text']
negative_reviews = df[df['Aggregate rating'] <= 2]['Rating text']
print("Top Positive Words:")
print(Counter(positive_reviews).most_common(5))
print("\nTop Negative Words:")
print(Counter(negative_reviews).most_common(5))
# 2. review length and rating
df['Review_Length'] = df['Rating text'].astype(str).apply(lambda x: len(x.split()))
plt.scatter(df['Review_Length'], df['Aggregate rating'])
plt.xlabel("Review Length")
plt.ylabel("Aggregate Rating")
plt.title("Review Length vs Rating")
plt.show()
