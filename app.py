import streamlit as st
from run import run
st.set_page_config(page_title='FP&A Analytics',layout='wide')
st.title('FP&A Analytics | Management decision support')
st.caption('Synthetic business cases • INR • Illustrative assumptions')
@st.cache_data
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
