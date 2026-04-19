import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Poll Results Visualizer",
    layout="wide",
    page_icon="📊"
)

# -----------------------------
# CLEAN MODERN UI CSS
# -----------------------------
st.markdown("""
<style>

/* BACKGROUND */
[data-testid="stAppViewContainer"] {
    background: #f5f7fb;
}

/* HEADER */
.main-title {
    font-size: 38px;
    font-weight: 700;
    color: #1e293b;
}
.subtitle {
    font-size: 16px;
    color: #64748b;
    margin-bottom: 25px;
}

/* KPI CARDS */
.kpi-card {
    background: white;
    padding: 18px;
    border-radius: 14px;
    box-shadow: 0 4px 14px rgba(0,0,0,0.08);
    text-align: center;
    transition: 0.3s;
}
.kpi-card:hover {
    transform: translateY(-4px);
}
.kpi-title {
    font-size: 13px;
    color: #64748b;
}
.kpi-value {
    font-size: 26px;
    font-weight: bold;
    color: #0f172a;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: #ffffff;
}

/* SECTION HEADINGS */
h2, h3 {
    color: #1e293b;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# HEADER
# -----------------------------
st.markdown('<div class="main-title">📊 Poll Results Visualizer</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Transforming survey data into clear, actionable insights</div>', unsafe_allow_html=True)

# -----------------------------
# LOAD DATA
# -----------------------------
df = pd.read_csv("data/poll_data.csv")
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("🔍 Filters")

region = st.sidebar.multiselect("Region", df["Region"].unique(), default=df["Region"].unique())
age = st.sidebar.multiselect("Age Group", df["Age_Group"].unique(), default=df["Age_Group"].unique())
gender = st.sidebar.multiselect("Gender", df["Gender"].unique(), default=df["Gender"].unique())

filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Age_Group"].isin(age)) &
    (df["Gender"].isin(gender))
]

# -----------------------------
# KPI CARDS
# -----------------------------
col1, col2, col3, col4 = st.columns(4)

col1.markdown(f"""
<div class="kpi-card">
    <div class="kpi-title">Total Responses</div>
    <div class="kpi-value">{len(filtered_df)}</div>
</div>
""", unsafe_allow_html=True)

col2.markdown(f"""
<div class="kpi-card">
    <div class="kpi-title">Regions</div>
    <div class="kpi-value">{filtered_df["Region"].nunique()}</div>
</div>
""", unsafe_allow_html=True)

col3.markdown(f"""
<div class="kpi-card">
    <div class="kpi-title">Questions</div>
    <div class="kpi-value">{filtered_df["Question"].nunique()}</div>
</div>
""", unsafe_allow_html=True)

col4.markdown(f"""
<div class="kpi-card">
    <div class="kpi-title">Avg / Day</div>
    <div class="kpi-value">{round(len(filtered_df)/365, 2)}</div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# -----------------------------
# QUESTION SELECT
# -----------------------------
question = st.selectbox("📌 Select Question", filtered_df["Question"].unique())

q_df = filtered_df[filtered_df["Question"] == question]

bar_data = q_df["Answer"].value_counts().reset_index()
bar_data.columns = ["Answer", "Count"]

# -----------------------------
# BAR CHART
# -----------------------------
st.subheader("📊 Response Distribution")

fig_bar = px.bar(
    bar_data,
    x="Answer",
    y="Count",
    color="Answer",
    color_discrete_sequence=px.colors.qualitative.Set2
)
st.plotly_chart(fig_bar, use_container_width=True)

# -----------------------------
# DONUT CHART
# -----------------------------
st.subheader("🥧 Percentage Share")

fig_pie = px.pie(
    bar_data,
    names="Answer",
    values="Count",
    hole=0.5,
    color_discrete_sequence=px.colors.qualitative.Pastel
)
st.plotly_chart(fig_pie, use_container_width=True)

# -----------------------------
# REGION ANALYSIS
# -----------------------------
st.subheader("🌍 Region Analysis")

region_data = filtered_df.groupby("Region").size().reset_index(name="Count")

fig_region = px.bar(
    region_data,
    x="Region",
    y="Count",
    color="Region",
    color_discrete_sequence=px.colors.qualitative.Bold
)
st.plotly_chart(fig_region, use_container_width=True)

# -----------------------------
# TREND ANALYSIS
# -----------------------------
st.subheader("📈 Trend Analysis")

trend = filtered_df.groupby("Date").size().reset_index(name="Responses")

fig_trend = px.line(
    trend,
    x="Date",
    y="Responses"
)
st.plotly_chart(fig_trend, use_container_width=True)

# -----------------------------
# HEATMAP
# -----------------------------
st.subheader("🔥 Region vs Answer Heatmap")

heatmap_data = pd.crosstab(filtered_df["Region"], filtered_df["Answer"])

fig_heatmap = px.imshow(
    heatmap_data,
    text_auto=True,
    color_continuous_scale="Blues"
)
st.plotly_chart(fig_heatmap, use_container_width=True)

# -----------------------------
# INSIGHTS
# -----------------------------
st.subheader("💡 Key Insights")

top_answer = bar_data.iloc[0]["Answer"]
top_region = filtered_df["Region"].value_counts().idxmax()

st.success(f"🔥 Most popular answer: **{top_answer}**")
st.info(f"📍 Most active region: **{top_region}**")

# -----------------------------
# FOOTER
# -----------------------------
st.markdown("---")
st.markdown("### 🚀 Poll Results Visualizer Dashboard")