import pandas as pd

def analyse(d):
    d=d.sort_values('month').copy()
    d['forecast']=d.revenue.shift(12)*1.08
    d['absolute_error']=(d.revenue-d.forecast).abs()
    d['ape']=d.absolute_error/d.revenue.replace(0,float('nan'))
    future=pd.DataFrame({'month':range(int(d.month.max())+1,int(d.month.max())+13),'forecast':d.revenue.iloc[-12:].to_numpy()*1.08})
    return pd.concat([d,future],ignore_index=True)
