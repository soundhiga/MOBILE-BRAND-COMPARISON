import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import seaborn as sns
import matplotlib.pyplot as plt
from textblob import TextBlob
import emoji
import os

# ===================================
# PAGE SETTINGS
# ===================================
st.set_page_config(page_title="📱 Mobile Brand Comparison Dashboard", layout="wide")

# ===================================
# 💠 UPDATED PREMIUM THEME (FIXED DROPDOWNS + LABEL COLORS + RED TAB HEADERS)
# ===================================
st.markdown("""
    <style>

    /* MAIN BACKGROUND */
    .stApp {
        background: linear-gradient(135deg, #120c35 0%, #3a0ca3 40%, #4361ee 80%, #4cc9f0 100%);
        background-attachment: fixed;
        background-repeat: no-repeat;
        color: white !important;
    }

    /* SIDEBAR */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #240046, #3c096c, #5a189a);
        border-right: 2px solid rgba(255,255,255,0.25);
    }

    /* GLASS CARD */
    .glass {
        background: rgba(255,255,255,0.12);
        padding: 22px;
        border-radius: 20px;
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255,255,255,0.30);
        margin-bottom: 22px;
    }

    /* MAIN HEADINGS */
    h1, h2, h3, h4 {
        color: #E3F2FF !important;
        text-shadow: 0px 0px 10px rgba(255,255,255,0.7);
    }

    /* LABEL TEXT FIX */
    .stSelectbox label, .stMultiSelect label, .stRadio label {
        color: #F8F9FA !important;
        font-weight: 600 !important;
        text-shadow: 0 0 8px rgba(255,255,255,0.5);
    }

    /* TAB STYLE FIXED */
    div[data-baseweb="tab"] {
        background: rgba(255,255,255,0.18) !important;
        color: white !important;
        border-radius: 15px;
        padding: 10px 26px !important;
        font-weight: 600;
    }
    div[data-baseweb="tab"]:hover {
        background: rgba(255,255,255,0.35) !important;
        color: black !important;
    }

    /* RED COLOR FOR SPECIFIC TAB TITLES */
    button[role="tab"] p {
        color: white !important;
        font-weight: 700 !important;
    }
    /* Make selected text red */
    button[role="tab"][aria-selected="true"] p {
        color: #ff4b4b !important;   /* 🔴 PURE RED */
        text-shadow: 0px 0px 10px rgba(255,0,0,0.8);
    }

    /* DROPDOWN FIX */
    .stSelectbox div[data-baseweb="select"],
    .stMultiSelect div[data-baseweb="select"] {
        background-color: rgba(0,0,0,0.55) !important;
        color: white !important;
        border-radius: 10px !important;
    }

    /* OPTIONS */
    ul[role="listbox"] li {
        background-color: #1d1b3a !important;
        color: white !important;
    }
    ul[role="listbox"] li:hover {
        background-color: #3a0ca3 !important;
        color: #fff !important;
    }

    /* METRIC LABEL FIX - RED COLOR FOR SPECIFIC METRICS */
    div[data-testid="metric-container"] label {
        color: #ff4b4b !important;  /* 🔴 RED COLOR */
        font-weight: 700 !important;
        text-shadow: 0px 0px 8px rgba(255,0,0,0.6);
    }
    
    div[data-testid="metric-container"] div[data-testid="stMetricValue"] {
        color: #ff4b4b !important;  /* 🔴 RED COLOR FOR VALUES */
        font-weight: 800 !important;
    }

    </style>
""", unsafe_allow_html=True)


# ===================================
# LOAD DATA
# ===================================
@st.cache_data
def load_data():
    file_name = "Sentiment_Analyzed_Mobile_Brand_Comparison.xlsx"
    if not os.path.exists(file_name):
        st.error(f"❌ File not found: {file_name}")
        st.stop()

    try:
        df = pd.read_excel(file_name, engine="openpyxl")
    except:
        df = pd.read_csv(file_name)

    df.columns = (
        df.columns.str.strip().str.lower()
        .str.replace(" ", "_")
        .str.replace(r"[^a-z0-9_]", "", regex=True)
    )
    return df

df = load_data()


# ===================================
# HEADER
# ===================================
st.markdown('<div class="glass">', unsafe_allow_html=True)
st.title("📱 MOBILE BRAND COMPARISON DASHBOARD")
st.markdown("### Explore customer sentiment, visualize comparisons, and analyze insights interactively.")
st.success(f"✅ Dataset Loaded: {df.shape[0]} rows × {df.shape[1]} columns")
st.markdown('</div>', unsafe_allow_html=True)


# ===================================
# TABS
# ===================================
tab1, tab2, tab3, tab4 = st.tabs([
    "🏠 Overview",
    "📈 Visualization",
    "💬 Sentiment & Emoji Analysis",
    "🔍 Filtered Data"
])


# ===================================
# 🏠 OVERVIEW TAB
# ===================================
with tab1:
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.header("📊 Dataset Overview")

    col1, col2, col3 = st.columns(3)
    col1.markdown("<h3 style='color: #ff4b4b;'>Total Rows</h3>", unsafe_allow_html=True)
    col1.markdown(f"<h2 style='color: white;'>{df.shape[0]}</h2>", unsafe_allow_html=True)
    
    col2.markdown("<h3 style='color: #ff4b4b;'>Total Columns</h3>", unsafe_allow_html=True)
    col2.markdown(f"<h2 style='color: white;'>{df.shape[1]}</h2>", unsafe_allow_html=True)
    
    col3.markdown("<h3 style='color: #ff4b4b;'>Missing Values</h3>", unsafe_allow_html=True)
    col3.markdown(f"<h2 style='color: white;'>{df.isnull().sum().sum()}</h2>", unsafe_allow_html=True)

    st.subheader("🔹 Sample Data")
    st.dataframe(df.head(10))

    st.markdown('</div>', unsafe_allow_html=True)


# ===================================
# 📈 VISUALIZATION TAB
# ===================================
with tab2:
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.header("📈 Visualization")

    chart_type = st.selectbox("Choose Visualization Type", [
        "Bar Chart", "Line Chart", "Scatter Plot", "Box Plot",
        "Histogram", "Violin Plot", "Pie Chart", "Donut Chart",
        "Density Heatmap", "Bubble Chart", "Area Chart", "Correlation Heatmap"
    ])

    filter_col = st.selectbox("Filter Column", df.columns)
    unique_vals = df[filter_col].dropna().astype(str).unique()[:100]
    filter_val = st.selectbox("Select Value", ["All"] + list(unique_vals))

    df_filtered = df if filter_val == "All" else df[df[filter_col].astype(str) == filter_val]

    numeric_cols = df_filtered.select_dtypes(include=['int64', 'float64']).columns.tolist()
    categorical_cols = df_filtered.select_dtypes(include=['object']).columns.tolist()

    if chart_type in ["Bar Chart", "Line Chart", "Box Plot", "Violin Plot", "Area Chart"]:
        x_axis = st.selectbox("X-axis", categorical_cols + numeric_cols)
        y_axis = st.selectbox("Y-axis", numeric_cols)
    elif chart_type == "Scatter Plot":
        x_axis = st.selectbox("X-axis", numeric_cols)
        y_axis = st.selectbox("Y-axis", numeric_cols)
    elif chart_type == "Bubble Chart":
        x_axis = st.selectbox("X-axis", numeric_cols)
        y_axis = st.selectbox("Y-axis", numeric_cols)
        size_col = st.selectbox("Bubble Size Column", numeric_cols)
    elif chart_type == "Histogram":
        x_axis = st.selectbox("Select Column", numeric_cols)
    elif chart_type in ["Pie Chart", "Donut Chart"]:
        x_axis = st.selectbox("Category Column", categorical_cols)
        y_axis = st.selectbox("Value Column", numeric_cols)
    elif chart_type == "Density Heatmap":
        x_axis = st.selectbox("X-axis", numeric_cols)
        y_axis = st.selectbox("Y-axis", numeric_cols)

    hover_cols = st.multiselect("Hover Data", df.columns)

    # Plotting
    if chart_type == "Bar Chart":
        fig = px.bar(df_filtered, x=x_axis, y=y_axis, color=x_axis)
    elif chart_type == "Line Chart":
        fig = px.line(df_filtered, x=x_axis, y=y_axis, markers=True, color=x_axis)
    elif chart_type == "Scatter Plot":
        fig = px.scatter(df_filtered, x=x_axis, y=y_axis, color=x_axis)
    elif chart_type == "Box Plot":
        fig = px.box(df_filtered, x=x_axis, y=y_axis, color=x_axis)
    elif chart_type == "Histogram":
        fig = px.histogram(df_filtered, x=x_axis, nbins=25)
    elif chart_type == "Violin Plot":
        fig = px.violin(df_filtered, x=x_axis, y=y_axis, color=x_axis, box=True, points="all")
    elif chart_type == "Pie Chart":
        fig = px.pie(df_filtered, names=x_axis, values=y_axis)
    elif chart_type == "Donut Chart":
        fig = go.Figure(data=[go.Pie(labels=df_filtered[x_axis], values=df_filtered[y_axis], hole=0.5)])
    elif chart_type == "Density Heatmap":
        fig = px.density_heatmap(df_filtered, x=x_axis, y=y_axis)
    elif chart_type == "Bubble Chart":
        fig = px.scatter(df_filtered, x=x_axis, y=y_axis, size=size_col, color=x_axis)
    elif chart_type == "Area Chart":
        fig = px.area(df_filtered, x=x_axis, y=y_axis, color=x_axis)
    elif chart_type == "Correlation Heatmap":
        corr = df_filtered[numeric_cols].corr()
        fig, ax = plt.subplots(figsize=(8,5))
        sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
        st.pyplot(fig)
        st.markdown('</div>', unsafe_allow_html=True)
        st.stop()

    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)


# ===================================
# 💬 SENTIMENT TAB
# ===================================
with tab3:
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.header("💬 Sentiment & Emoji Analysis")

    text_cols = [c for c in df.columns if df[c].dtype == 'object']

    selected_col = st.selectbox("Select Text Column", text_cols)

    df["sentiment_score"] = df[selected_col].astype(str).apply(lambda x: TextBlob(x).sentiment.polarity)
    df["sentiment_label"] = df["sentiment_score"].apply(
        lambda s: "😊 Positive" if s > 0 else ("😠 Negative" if s < 0 else "😐 Neutral")
    )

    counts = df["sentiment_label"].value_counts()
    fig = px.pie(counts, names=counts.index, values=counts.values, hole=0.5)
    st.plotly_chart(fig, use_container_width=True)

    df["emojis"] = df[selected_col].astype(str).apply(lambda x: ''.join(c for c in x if c in emoji.EMOJI_DATA))

    emoji_counts = df["emojis"].apply(list).explode().value_counts().head(15)

    if not emoji_counts.empty:
        fig = px.bar(x=emoji_counts.index, y=emoji_counts.values)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No emojis found.")

    st.markdown('</div>', unsafe_allow_html=True)


# ===================================
# FILTERED DATA TAB
# ===================================
with tab4:
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.header("🔍 Filtered Data Preview")
    st.dataframe(df.head(20))
    st.markdown('</div>', unsafe_allow_html=True)