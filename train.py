import joblib
import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv('housing.csv').iloc[:,:-1].dropna()
print('read the dataset')

x = df.drop(columns='median_house_value')
y=df.median_house_value.copy()
print('split the dataset')
model_1 = LinearRegression().fit(x,y)
print('trained model')

joblib.dump(model_1,'model_1.joblib')
print('saved the model')