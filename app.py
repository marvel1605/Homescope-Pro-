from flask import Flask, render_template, request, jsonify, Response
from src.data_generator import generate_data
from src.model import train_price_model, predict_price

app = Flask(__name__)
DATA = generate_data(5000)
MODEL, METRICS = train_price_model(DATA)

def market_summary(df):
    s=(df.groupby('city',as_index=False).agg(latitude=('latitude','mean'),longitude=('longitude','mean'),median_price=('price','median'),avg_rent=('monthly_rent','mean'),rental_yield=('rental_yield','mean'),appreciation=('appreciation_rate','mean'),inventory=('inventory_months','mean'),days_on_market=('days_on_market','mean'),income=('median_income','mean'),population_growth=('population_growth','mean'),school_score=('school_score','mean'),crime_index=('crime_index','mean')))
    s['price_to_income']=s['median_price']/s['income']
    s['score']=(s['rental_yield'].rank(pct=True)*28+s['appreciation'].rank(pct=True)*27+s['population_growth'].rank(pct=True)*15+(1/s['inventory']).rank(pct=True)*10+(1/s['price_to_income']).rank(pct=True)*10+s['school_score'].rank(pct=True)*6+(1/s['crime_index']).rank(pct=True)*4)
    s['score']=(s['score']/s['score'].max()*100).round(1)
    s['signal']=s['score'].apply(lambda x:'BUY' if x>=82 else ('HOLD' if x>=65 else 'AVOID'))
    return s.sort_values('score',ascending=False)

@app.route('/')
def home():
    city=request.args.get('city','All Markets'); beds=request.args.get('beds',1,type=int)
    df=DATA[DATA.bedrooms>=beds].copy()
    if city!='All Markets': df=df[df.city==city]
    s=market_summary(df); best=s.iloc[0]
    rows=[]
    for _,r in s.iterrows():
        rows.append({'city':r.city,'score':float(r.score),'signal':r.signal,'median_price':round(r.median_price),'yield':round(r.rental_yield*100,2),'appreciation':round(r.appreciation*100,2),'inventory':round(r.inventory,1),'dom':round(r.days_on_market),'lat':r.latitude,'lon':r.longitude,'pti':round(r.price_to_income,2)})
    chart={'cities':[r['city'] for r in rows],'scores':[r['score'] for r in rows],'yields':[r['yield'] for r in rows],'appreciation':[r['appreciation'] for r in rows],'lat':[r['lat'] for r in rows],'lon':[r['lon'] for r in rows],'prices':[r['median_price'] for r in rows],'pti':[r['pti'] for r in rows]}
    return render_template('index.html',cities=sorted(DATA.city.unique()),selected_city=city,beds=beds,rows=rows,chart=chart,median_price=round(df.price.median()),avg_rent=round(df.monthly_rent.mean()),avg_yield=round(df.rental_yield.mean()*100,2),best_market=best.city,best_score=round(best.score),model_r2=round(METRICS['r2'],3),model_mae=round(METRICS['mae']),record_count=len(df))

@app.post('/api/predict')
def predict():
    p=request.get_json(force=True)
    try:
        value=predict_price(MODEL,int(p['bedrooms']),float(p['bathrooms']),int(p['sqft']),int(p['year_built']))
        return jsonify(ok=True,prediction=round(value))
    except Exception as e:
        return jsonify(ok=False,error=str(e)),400

@app.get('/download.csv')
def download():
    return Response(DATA.to_csv(index=False),mimetype='text/csv',headers={'Content-Disposition':'attachment; filename=homescope_data.csv'})

@app.get('/health')
def health(): return jsonify(status='ok',records=len(DATA))

if __name__=='__main__': app.run(debug=True)
