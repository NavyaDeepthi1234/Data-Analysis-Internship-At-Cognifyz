#TASK-2
#HIGHEST NUMBER OF RESTAURANT
#AVERAGE RATING FOR RESTAURANTS
#CITY WITH HIGHEST RATING
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
data_set=pd.read_excel("d:\\cognifyz\\dataset.xlsx")
top_city=data_set["City"].value_counts().head(1)
print("city with highest number of restarents:",top_city)
average_rating=data_set.groupby("City")["Aggregate rating"].mean()
average_rating.sort_values(ascending=False).head(10).plot(kind="bar")
print("top 10 average ratings",average_rating)
plt.title("Top 10 Average Rating For Restaurants")
plt.show()
highest_avg_rating=average_rating.max()
print("highest average rating:",highest_avg_rating)