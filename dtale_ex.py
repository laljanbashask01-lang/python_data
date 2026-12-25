import seaborn as sns
import dtale

df = sns.load_dataset("titanic")

# Force Dtale to use known working host and port
d = dtale.show(df, host='127.0.0.1', port=50000)
print("Dtale URL:", d._main_url)

# Prevent the script from exiting immediately
input("Press Enter to stop server...\n")
