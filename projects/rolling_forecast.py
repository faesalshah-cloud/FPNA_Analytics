import pandas as pd

def analyse(d):
    history=d.sort_values('month').revenue
    growth=(history.iloc[-1]/history.iloc[-13])**(1/12)-1
    rows=[]
    for scenario,adjustment in [('base',0),('upside',.005),('downside',-.005)]:
        for h in range(1,19):
            revenue=history.iloc[-1]*(1+growth+adjustment)**h
            rows.append(dict(month=int(d.month.max())+h,scenario=scenario,revenue=revenue,ebitda=revenue*.14))
    return pd.DataFrame(rows)
