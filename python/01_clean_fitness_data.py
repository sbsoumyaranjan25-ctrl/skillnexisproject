import pandas as pd
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT/'data/raw/data.csv')
df['Date']=pd.to_datetime(df['Date'].astype(str).str.strip().str.strip("'").str.strip('"'),errors='coerce')
df['Calories']=pd.to_numeric(df['Calories'],errors='coerce')
df['Calories']=df['Calories'].fillna(df['Calories'].median())
df=df.dropna(subset=['Date']).sort_values('Date')
df['Calories_per_Minute']=df['Calories']/df['Duration'].replace(0,pd.NA)
out=ROOT/'data/processed/fitness_clean.csv'; out.parent.mkdir(parents=True,exist_ok=True); df.to_csv(out,index=False)
print(f'Saved {len(df)} cleaned rows to {out}')
