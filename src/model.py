import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error

FEATURES=['bedrooms','bathrooms','sqft','year_built']

def train_price_model(df):
    X=df[FEATURES]; y=df['price']
    Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42)
    model=RandomForestRegressor(n_estimators=100,min_samples_leaf=2,random_state=42,n_jobs=1)
    model.fit(Xtr,ytr); pred=model.predict(Xte)
    return model, {'r2':float(r2_score(yte,pred)),'mae':float(mean_absolute_error(yte,pred))}

def predict_price(model, bedrooms, bathrooms, sqft, year_built):
    row=pd.DataFrame([dict(bedrooms=bedrooms,bathrooms=bathrooms,sqft=sqft,year_built=year_built)])
    return float(model.predict(row)[0])
