#task3
#price range among the restaurants
#percentage of restaurents in each price range category
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
data_set=pd.read_excel("d:\\cognifyz\\dataset.xlsx")
price_range=data_set["Price range"].value_counts()
print("price range:",price_range)
price_range.plot(kind="bar")
plt.xlabel("Price Range")
plt.ylabel("Number Of Restaurants")
plt.title("Price Range Distibution")
plt.show()
price_percentage=(price_range/price_range.sum())*100
print(price_percentage)
