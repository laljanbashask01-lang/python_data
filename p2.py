import datetime
import pandas as pd
today_date=datetime.datetime.today()
print(today_date)
print(today_date-datetime.timedelta(3))
days=[ today_date-datetime.timedelta(i) for i in range(0,15)]
data=pd.DataFrame(days)
data.columns=['Day']
print(data)
print(data['Day'].dt.dayofweek)
print(data['Day'].dt.hour)
print(data['Day'].dt.minute)
