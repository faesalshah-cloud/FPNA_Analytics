# FPNA_Analytics
Real-world FP&amp;A analytics, financial forecasting, budgeting and business intelligence projects using Python, SQL and Streamlit.


# FP&A Analytics

Seven illustrative Indian business cases, using synthetic INR data. No actual company records.

| Project | Method | Business decision |
|---|---|---|
| Budget variance | Two-factor price and volume bridge | Explain revenue and profit deviations |
| Rolling forecast | Historical growth, 18 months, three scenarios | Update financial outlook |
| Zero-based budget | Priority-based expense approval | Identify savings |
| Cash forecast | 13-week receipts and payments | Identify funding gaps |
| Cost centre | Headcount-based overhead allocation | Assess profitability |
| Workforce | Average headcount and salary | Control payroll |
| Revenue forecast | Seasonal naive plus 8% growth | Forecast demand and measure historical errors |

## Run locally

```bash
pip install -r requirements.txt
python run.py
python -m unittest discover -s tests -v
streamlit run app.py
```

Inputs are in data/, analytical modules in projects/, generated results in outputs/. GitHub Actions runs eight tests and publishes output CSVs as an artifact. Deploy app.py on Streamlit Community Cloud.

## Limitations

No product mix decomposition, statistical optimisation or fitted ML model. Rolling scenarios use illustrative growth adjustments. Cash opening balance INR 250,000, minimum reserve INR 100,000; gaps are unfunded. Cost centre overhead INR 600,000 allocated by headcount. Workforce assumes mid-month movements. Revenue growth assumption is illustrative, not estimated from a holdout. Dashboard aggregations are exploratory; ratios and balances should not be summed across periods.
