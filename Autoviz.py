import pandas as pd
from autoviz.AutoViz_Class import AutoViz_Class
import matplotlib.pyplot as plt

# Load Titanic dataset directly
df = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv")

# AutoViz from DataFrame
AV = AutoViz_Class()
dft = AV.AutoViz(
    "",
    sep=",",
    depVar="",  # Leave blank if you're just exploring
    dfte=df,    # <-- Directly passing the dataframe
    header=0,
    verbose=1,
    lowess=False,
    chart_format="svg",
    max_rows_analyzed=150000,
    max_cols_analyzed=30,
     save_plot_dir=None 
)
plt.show()
