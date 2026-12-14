# FPNA_Analytics

**Shah Faisal | Finance & Analytics**
Illustrative FP&amp;A analytics, financial forecasting, budgeting and business intelligence projects using Python, SQL and Streamlit.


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


## Live dashboard

[![Launch Streamlit dashboard](https://img.shields.io/badge/Streamlit-Launch%20dashboard-FF4B4B?logo=streamlit&logoColor=white)](https://shah-fpna-analytics.streamlit.app/)

[Open FP&A Analytics Studio](https://shah-fpna-analytics.streamlit.app/) — public synthetic-data demonstration. Deployment confirmed by the portfolio owner; independent browser verification pending.

### Explore the finance analytics portfolio

| Application | Live demo | Source |
|---|---|---|
| Financial Modelling Studio | [Launch](https://shah-financial-modelling.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/Financial_Modelling) |
| FP&A Analytics Studio (this project) | [Launch](https://shah-fpna-analytics.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/FPNA_Analytics) |
| Finance Process Intelligence | [Launch](https://shah-finance-process.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/Finance_Process_Analytics) |
| Corporate Finance Studio | [Launch](https://shah-corporate-finance.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/Corporate_Finance) |
| AI Finance Intelligence | [Launch](https://shah-ai-finance.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/AI_Finance_Automation) |
| Infrastructure Finance Studio | [Launch](https://shah-infrastructure-finance.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/Infrastructure_Project_Finance) |


## Professional profile

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Shah%20Faisal-0A66C2?logo=linkedin)](https://www.linkedin.com/in/shahfaisal11/)

[Shah Faisal | Finance & Analytics](https://faesalshah-cloud.github.io/)
