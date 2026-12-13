import streamlit as st
from run import run
st.set_page_config(page_title="FP&A Analytics Studio", layout="wide", initial_sidebar_state="expanded")
st.title("FP&A Analytics Studio")
st.sidebar.caption("Shah Faisal | Finance & Analytics | Portfolio demonstration")
st.sidebar.markdown("[Source code](https://github.com/faesalshah-cloud/FPNA_Analytics)")
st.sidebar.info("Synthetic data only. Not financial advice or a production client system.")
st.caption('Synthetic business cases • INR • Illustrative assumptions')
@st.cache_data(max_entries=1, show_spinner='Preparing financial datasets...')
def load():
    return run()
results=load()
key=st.sidebar.selectbox('Project',list(results),format_func=lambda x:x.replace('_',' ').title())
df=results[key]
st.subheader(key.replace('_',' ').title())
st.dataframe(df,hide_index=True)
numeric=list(df.select_dtypes('number').columns)
axis=st.selectbox('Horizontal axis',list(df.columns))
metrics=st.multiselect('Metrics',[c for c in numeric if c!=axis],default=[c for c in numeric if c!=axis][-1:])
if metrics:
    if key=='rolling_forecast' and axis=='month':
        st.line_chart(df.pivot(index='month',columns='scenario',values=metrics[0]))
    else:
        st.bar_chart(df.groupby(axis)[metrics].mean() if df[axis].duplicated().any() else df.set_index(axis)[metrics])
        st.caption('Repeated axis values show arithmetic means; use the table for totals and weighted ratios.')
st.download_button('Download analysis CSV',df.to_csv(index=False),key+'.csv','text/csv')
