import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
orders=pd.read_excel(ROOT/'data/raw/global_superstore_2016.xlsx',sheet_name='Orders')
orders['Order Date']=pd.to_datetime(orders['Order Date'],errors='coerce'); orders['Ship Date']=pd.to_datetime(orders['Ship Date'],errors='coerce')
orders=orders.drop_duplicates(subset=['Row ID']).dropna(subset=['Order Date','Sales','Profit'])
orders['Order Year']=orders['Order Date'].dt.year; orders['Order Month']=orders['Order Date'].dt.to_period('M').astype(str)
orders['Profit Margin']=orders['Profit']/orders['Sales'].replace(0,pd.NA)
out=ROOT/'data/processed/superstore_orders_clean.csv'; out.parent.mkdir(parents=True,exist_ok=True); orders.to_csv(out,index=False)
print('Rows:',len(orders),'Sales:',round(orders.Sales.sum(),2),'Profit:',round(orders.Profit.sum(),2))
print(orders.groupby('Category')[['Sales','Profit']].sum().round(2))
