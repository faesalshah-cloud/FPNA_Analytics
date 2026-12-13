import pandas as pd

def analyse(d):
    d=d.copy()
    d['approved_budget']=d.minimum_cost+d.optional_cost.where(d.priority>=4,0)
    d['savings']=d.previous_budget-d.approved_budget
    return d
