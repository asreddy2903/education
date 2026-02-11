import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

# -------------------------
# Page Config
# -------------------------
st.set_page_config(page_title="Education Dashboard", layout="wide")

st.title("📚 Education Analytics Dashboard")

# -------------------------
# Load Data
# -------------------------
@st.cache_data
def load_data():
    df = pd.read_excel("education_practice_data.xlsx")
    return df

df = load_data()

# -------------------------
# Sidebar Filters
# -------------------------
st.sidebar.header("🔍 Filter Data")

state = st.sidebar.selectbox("Select State", df["State"].unique())
year = st.sidebar.selectbox("Select Year", sorted(df["Year"].unique()))
area = st.sidebar.selectbox("Select Area", df["Area"].unique())

filtered_df = df[
    (df["State"] == state) &
    (df["Year"] == year) &
    (df["Area"] == area)
]

# -------------------------
# KPI Section
# -------------------------
st.subheader("📊 Key Indicators")

col1, col2, col3, col4 = st.columns(4)

if not filtered_df.empty:
    col1.metric("Literacy Rate (%)", int(filtered_df["Literacy Rate (%)"].values[0]))
    col2.metric("Gross Enrolment Ratio (%)", int(filtered_df["Gross Enrolment Ratio (%)"].values[0]))
    col3.metric("Dropout Rate (%)", int(filtered_df["Dropout Rate (%)"].values[0]))
    col4.metric("Digital Access (%)", int(filtered_df["Digital Access (% Schools)"].values[0]))
else:
    st.warning("No data available for selected filters")

# -------------------------
# Trend Analysis
# -------------------------
st.subheader("📈 Trends Over Years")

trend_df = df[(df["State"] == state) & (df["Area"] == area)]

fig1 = px.line(
    trend_df,
    x="Year",
    y=["Literacy Rate (%)", "Gross Enrolment Ratio (%)", "Dropout Rate (%)"],
    markers=True,
    title="Education Indicators Trend"
)

st.plotly_chart(fig1, use_container_width=True)

# -------------------------
# Area Comparison
# -------------------------
st.subheader("🏙 Rural vs Urban Comparison")

area_df = df[(df["State"] == state) & (df["Year"] == year)]

fig2 = px.bar(
    area_df,
    x="Area",
    y=["Literacy Rate (%)", "Gross Enrolment Ratio (%)", "Dropout Rate (%)"],
    barmode="group",
    title="Area-wise Comparison"
)

st.plotly_chart(fig2, use_container_width=True)

# -------------------------
# Pupil Teacher Ratio Chart
# -------------------------
st.subheader("👩‍🏫 Pupil-Teacher Ratio")

fig3 = px.bar(
    area_df,
    x="Area",
    y="Pupil-Teacher Ratio",
    title="Pupil-Teacher Ratio by Area"
)

st.plotly_chart(fig3, use_container_width=True)

# -------------------------
# Correlation Heatmap
# -------------------------
st.subheader("🔗 Correlation Heatmap")

numeric_df = df.select_dtypes(include=['int64', 'float64'])

fig4, ax = plt.subplots()
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", ax=ax)
st.pyplot(fig4)

# -------------------------
# Raw Data Option
# -------------------------
st.subheader("📄 View Raw Data")

if st.checkbox("Show Data"):
    st.dataframe(df)
