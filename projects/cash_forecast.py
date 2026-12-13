import pandas as pd

def analyse(d):
    d=d.sort_values('week').copy()
    d['net_cash']=d.collections-d.payroll-d.suppliers-d.other
    d['closing_cash']=250000+d.net_cash.cumsum()
    d['opening_cash']=d.closing_cash-d.net_cash
    d['funding_gap']=(100000-d.closing_cash).clip(lower=0)
    return d
