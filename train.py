import pandas as pd, joblib
from sklearn.ensemble import RandomForestRegressor
data=pd.read_csv("data/battery_data.csv")
X=data[['cycle','voltage','current','temperature']]
y=data['SOH']
model=RandomForestRegressor().fit(X,y)
joblib.dump(model,"model/model.pkl")
print("done")
