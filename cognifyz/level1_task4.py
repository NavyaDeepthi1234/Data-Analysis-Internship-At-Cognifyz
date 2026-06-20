#task-4 
#percentage of restaurants that offer online delivery 
#average ratings of restaurants with and without online delivery.
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
data_set = pd.read_excel("d:\\cognifyz\\dataset.xlsx")
#percentage of resraurants
total_restaurants = len(data_set)
has_online_delivery = data_set[data_set['Has Online delivery'] == "Yes"]
online_delivery_count = len(has_online_delivery)
percentage = (online_delivery_count / total_restaurants) * 100
print("Percentage of restaurants offering online delivery:", round(percentage, 2), "%")
#average rating of restaurants
avg_rating_with_delivery = data_set[data_set['Has Online delivery'] == 'Yes']['Aggregate rating'].mean()
avg_rating_without_delivery = data_set[data_set['Has Online delivery'] == 'No']['Aggregate rating'].mean()
print("Average rating of restaurants WITH online delivery:", round(avg_rating_with_delivery, 2))
print("Average rating of restaurants WITHOUT online delivery:", round(avg_rating_without_delivery, 2))
avg_ratings = data_set.groupby('Has Online delivery')['Aggregate rating'].mean()
avg_ratings.plot(kind='bar')
plt.xlabel("Online Delivery")
plt.ylabel("Average Rating")
plt.title("Average Ratings: Online Delivery vs No Delivery")
plt.show()
