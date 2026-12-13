import pandas as pd

def analyse(d):
    d=d.sort_values(['department','month']).copy()
    d['closing_headcount']=d.opening_headcount+d.hires-d.exits
    d['average_headcount']=(d.opening_headcount+d.closing_headcount)/2
    d['salary_cost']=d.average_headcount*d.monthly_salary
    d['budget_variance']=d.salary_cost-d.salary_budget
    return d
