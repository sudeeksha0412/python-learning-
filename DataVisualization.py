# import pandas as pd
# data=pd.read_csv('data.csv')
# print(data.head(10))
import pandas as pd
import matplotlib.pyplot as plt
data=pd.read_csv('data.csv')
plt.scatter(data['day'],data['tip'])
plt.title("Scatter Pot")
plt.xlabel('Day')
plt.ylabel('Tip')
plt.show()
