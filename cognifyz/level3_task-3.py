#task-3
import pandas as pd
import matplotlib.pyplot as plt
# Load dataset
df = pd.read_excel("d:\\cognifyz\\dataset.xlsx")
# Total restaurants in each price range
total = df.groupby('Price range')['Cuisines'].count()
# Count of Yes for Online Delivery and Table Booking
online = df[df['Has Online delivery']=='Yes'].groupby('Price range')['Cuisines'].count()
table = df[df['Has Table booking']=='Yes'].groupby('Price range')['Cuisines'].count()
# Calculate percentage
online_percent = (online / total) * 100
table_percent = (table / total) * 100
# Combine into one DataFrame
price_service = pd.DataFrame({
    'Online Delivery %': online_percent,
    'Table Booking %': table_percent
})
print(price_service)
price_service.plot(kind='bar')
plt.xlabel("Price Range")
plt.ylabel("Service Availability (%)")
plt.title("Price Range vs Online Delivery & Table Booking")
plt.show()
