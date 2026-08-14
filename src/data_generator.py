import numpy as np
import pandas as pd

CITY_PROFILES = {
    'Dallas, TX': (32.7767,-96.7970,390000,2200,.060,78000),
    'Austin, TX': (30.2672,-97.7431,520000,2450,.045,86000),
    'Houston, TX': (29.7604,-95.3698,330000,2050,.050,72000),
    'Phoenix, AZ': (33.4484,-112.0740,445000,2250,.055,74000),
    'Atlanta, GA': (33.7490,-84.3880,410000,2300,.058,76000),
    'Denver, CO': (39.7392,-104.9903,590000,2600,.038,88000),
    'Charlotte, NC': (35.2271,-80.8431,375000,2150,.064,75000),
    'Tampa, FL': (27.9506,-82.4572,430000,2400,.052,71000),
    'Nashville, TN': (36.1627,-86.7816,455000,2350,.057,77000),
    'Raleigh, NC': (35.7796,-78.6382,420000,2250,.061,81000),
}

def generate_data(n=5000, seed=42):
    rng = np.random.default_rng(seed)
    rows=[]
    for city in rng.choice(list(CITY_PROFILES), n):
        lat,lon,base,rent,growth,income = CITY_PROFILES[city]
        beds=int(rng.integers(1,6)); baths=float(rng.choice([1,1.5,2,2.5,3,3.5,4]))
        sqft=int(np.clip(rng.normal(1600+beds*235,430),650,4600)); year=int(rng.integers(1965,2026)); age=2026-year
        price=max(base+(sqft-1900)*125+beds*11500+baths*9500-age*820+rng.normal(0,43000),120000)
        monthly=max(rent+(sqft-1800)*.44+beds*78+rng.normal(0,175),900)
        appreciation=float(np.clip(rng.normal(growth,.018),-.02,.14))
        inventory=float(np.clip(rng.normal(3.6-appreciation*8,.8),.8,8))
        dom=int(np.clip(rng.normal(39-appreciation*120,12),5,120))
        med_income=float(np.clip(rng.normal(income,9000),42000,145000))
        crime=float(np.clip(rng.normal(45,16),8,95)); school=float(np.clip(rng.normal(7.1,1.3),2.5,10))
        pop=float(np.clip(rng.normal(growth*.55,.012),-.02,.07))
        rows.append(dict(city=city,latitude=lat,longitude=lon,price=price,monthly_rent=monthly,
            rental_yield=(monthly*12)/price,appreciation_rate=appreciation,inventory_months=inventory,
            days_on_market=dom,median_income=med_income,crime_index=crime,school_score=school,
            population_growth=pop,bedrooms=beds,bathrooms=baths,sqft=sqft,year_built=year))
    return pd.DataFrame(rows)
