import pandas as pd

def analyse(d):
    d=d.copy()
    d['budget_revenue']=d.budget_units*d.budget_price
    d['actual_revenue']=d.actual_units*d.actual_price
    d['volume_variance']=(d.actual_units-d.budget_units)*d.budget_price
    d['price_variance']=d.actual_units*(d.actual_price-d.budget_price)
    d['revenue_variance']=d.actual_revenue-d.budget_revenue
    d['profit_variance']=d.revenue_variance-(d.actual_cost-d.budget_cost)
    return d
