#data cleaning
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
data_set=pd.read_excel('d:\\cognifyz\\dataset.xlsx')
print(data_set.info())
data_set.duplicated().sum()




#TASK -1
#TOP THREE CUISINES
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
data_set=pd.read_excel('d:\\cognifyz\\dataset.xlsx')
#print(data_set)
top3_Cuisines=data_set["Cuisines"].value_counts().head(3)
print(top3_Cuisines)
top3_Cuisines.plot(kind="bar")
plt.title("Top Three Cuisines")
plt.show()