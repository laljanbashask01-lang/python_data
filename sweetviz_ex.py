import sweetviz as sv
import seaborn as sns
df = sns.load_dataset("titanic")
report = sv.analyze(df)

# Generate and save the HTML report
report.show_html("sweetviz_report.html")

print("Sweetviz report created: sweetviz_report.html")