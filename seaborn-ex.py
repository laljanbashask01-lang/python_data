import seaborn as sns
import matplotlib.pyplot as plt
data=sns.load_dataset("tips")
print(data.head())
sns.distplot(data['tip']) # check distribution of coloumn feature
plt.show()
sns.lineplot(data=data, x="total_bill", y="tip")
plt.title("Line Plot: Total Bill vs Tip")
plt.show()
#sns.joinplot(x='tip',y='total_bill',data=data)
#plt.show()

sns.pairplot(data,hue='sex')
plt.show()
