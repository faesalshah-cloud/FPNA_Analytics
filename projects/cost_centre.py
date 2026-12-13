import pandas as pd

def analyse(d):
    d=d.copy()
    d['allocated_overhead']=600000*d.headcount/d.headcount.sum()
    d['profit']=d.revenue-d.direct_cost-d.allocated_overhead
    d['margin']=d.profit/d.revenue
    return d
