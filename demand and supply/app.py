import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load your CSV data
@st.cache_data
def load_data():
    return pd.read_csv(r"c:\Users\NIHARIKA\Downloads\telangana_clothing_demand_supply_1000.csv")

df = load_data()

# Month descriptions
month_descriptions = {
    'Jan': "Start of the year — often high demand due to winter sales.",
    'Feb': "Transitional month — moderate demand, mostly urban-centric.",
    'Mar': "Spring shopping season begins.",
    'Apr': "Summer starts — demand for cotton clothing increases.",
    'May': "Peak summer — high demand for lightweight clothes.",
    'Jun': "Pre-monsoon — demand slightly dips.",
    'Jul': "Monsoon season begins — demand shifts.",
    'Aug': "Festive season starts — rising demand.",
    'Sep': "Moderate demand — stable supply.",
    'Oct': "Dussehra & Diwali — peak festive shopping.",
    'Nov': "End-of-season sales — higher supply.",
    'Dec': "Winter shopping and year-end clearance."
}

# Sidebar filters
st.sidebar.title("📅 Filter Options")
year_options = sorted(df['Year'].unique())
selected_year = st.sidebar.selectbox("Select Year", year_options)

month_options = df['Month'].unique()
selected_month = st.sidebar.selectbox("Select Month", month_options)

# Filtered Data
filtered_df = df[(df['Year'] == selected_year) & (df['Month'] == selected_month)]

# Title
st.title("👚Clothing Demand & Supply Dashboard")
st.markdown(f"## 📅 {selected_month} {selected_year}")
st.info(month_descriptions.get(selected_month, "No description available."))

# BAR CHART
st.subheader("📊 District-wise Demand vs Supply")
bar_df = filtered_df.groupby('District')[['Demand', 'Supply']].sum()
st.bar_chart(bar_df)

# LINE CHART
st.subheader(f"📈 Monthly Trend of Demand & Supply in {selected_year}")
monthly_trend = df[df['Year'] == selected_year].groupby('Month')[['Demand', 'Supply']].sum().reindex(month_descriptions.keys())
st.line_chart(monthly_trend)

# PIE CHARTS
st.subheader("🥧 Demand & Supply Distribution by District")
col1, col2 = st.columns(2)

with col1:
    st.markdown("**Demand Share**")
    fig1, ax1 = plt.subplots()
    ax1.pie(bar_df['Demand'], labels=bar_df.index, autopct='%1.1f%%')
    ax1.axis('equal')
    st.pyplot(fig1)

with col2:
    st.markdown("**Supply Share**")
    fig2, ax2 = plt.subplots()
    ax2.pie(bar_df['Supply'], labels=bar_df.index, autopct='%1.1f%%')
    ax2.axis('equal')
    st.pyplot(fig2)

# Raw data table
with st.expander("📋 View Raw Data"):
    st.dataframe(filtered_df)
