import seaborn as sns
import matplotlib.pyplot as plt
df=sns.load_dataset("tips")
sns.lineplot(data=df, x="total_bill", y="tip")
plt.title("Line Plot: Total Bill vs Tip")
plt.show() #You want to show how one numeric variable changes with another.
sns.scatterplot(data=df, x="total_bill", y="tip", hue="sex")
plt.title("Scatter Plot with Hue")
plt.show()#You want to explore correlations or clustering between two numeric columns.
sns.regplot(data=df, x="total_bill", y="tip")
plt.title("Regression Line")
plt.show()#You want to visualize linear relationships and model fit.
sns.boxplot(data=df, x="day", y="total_bill", hue="sex")
plt.title("Box Plot: Day vs Total Bill")
plt.show()#You want to compare the spread and outliers between categories.
sns.violinplot(data=df, x="day", y="total_bill", hue="sex", split=True)
plt.title("Violin Plot")
plt.show()#You want a more detailed look at distribution shape compared to a box plot.
sns.barplot(data=df, x="day", y="total_bill", hue="sex")
plt.title("Bar Plot")
plt.show()#You want to summarize means (or medians) per category.
#corr = df.corr()
#sns.heatmap(corr, annot=True, cmap="coolwarm")
#plt.title("Correlation Heatmap")
#plt.show()#You want to visualize relationships (e.g., correlation) in a matrix.