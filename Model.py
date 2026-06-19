import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import pickle

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

'''Load dataset'''
df = pd.read_csv(r"M:\me\stock_predictor\EW-MAX.csv")

print(df.head())
print(list(df.columns))

'''find missing data'''
print(df.isnull().sum())
print(df.info())

'''features and target'''
x = df[['Open','High','Low','Volume']]
y = df['Close']

'''train test split'''
X_train, X_test, y_train, y_test = train_test_split(
    x, y, test_size=0.2, random_state=42
)

'''pipeline'''
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LinearRegression())
])

'''train model'''
pipeline.fit(X_train, y_train)

'''prediction'''
y_pred = pipeline.predict(X_test)

'''model accuracy'''
print("R2 Score:", r2_score(y_test, y_pred))

'''save model'''
pickle.dump(pipeline, open("stock_model.pkl", "wb"))