import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.graph_objects as go
import plotly.express as px
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# -----------------------
# Database Connection
# -----------------------

db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")
db_host = os.getenv("DB_HOST")
db_name = os.getenv("DB_NAME")

engine = create_engine(
    f"mysql+pymysql://{db_user}:{db_password}@{db_host}/{db_name}"
)

# -----------------------
# Page Config & Styling
# -----------------------

st.set_page_config(
    page_title="E-Commerce Dashboard",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# Professional, modern dashboard style
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    * {
        margin: 0;
        padding: 0;
    }
    
    html, body, [data-testid="stAppViewContainer"] {
        background-color: #f5f7fa;
    }
    
    #MainMenu, footer {visibility: hidden;}
    
    body {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
        background-color: #f5f7fa;
        color: #1a202c;
    }
    
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2.5rem;
        padding-left: 2rem;
        padding-right: 2rem;
        max-width: 1400px;
    }
    
    [data-testid="stHeader"] {
        background: transparent;
        border: none;
        margin-bottom: 0;
    }
    
    [data-testid="metric-container"] {
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%) !important;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
        padding: 24px 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        margin-bottom: 12px;
        min-height: 100px;
        color: #000000 !important;
        transition: all 0.3s ease;
    }
    
    [data-testid="metric-container"]:hover {
        box-shadow: 0 8px 16px rgba(0, 0, 0, 0.1);
        border-color: #cbd5e0;
        transform: translateY(-2px);
    }
    
    [data-testid="metric-container"] label {
        font-size: 0.85rem;
        font-weight: 500;
        color: #000000;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    [data-testid="metric-container"] > div:last-child {
        font-size: 2rem !important;
        font-weight: 800 !important;
        color: #000000 !important;
        margin-top: 0.5rem !important;
    }
    
    [data-testid="metric-container"] > div:last-child > div {
        color: #000000 !important;
    }
    
    [data-testid="metric-container"] > div:last-child span {
        color: #000000 !important;
    }
    
    [data-testid="metric-container"] > div:last-child p {
        color: #000000 !important;
    }
    
    h1, .stTitle {
        color: #1a202c;
        font-size: 2.5rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
        font-family: 'Inter', sans-serif;
        letter-spacing: -0.5px;
    }
    
    h2, .stMarkdown h2 {
        color: #000000;
        font-size: 1.4rem;
        font-weight: 700;
        margin-top: 2.5rem;
        margin-bottom: 1.5rem;
        padding-bottom: 0.5rem;
        border-bottom: 3px solid #e2e8f0;
        font-family: 'Inter', sans-serif;
    }
    
    .stDataFrame {
        background: #ffffff;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
        margin-top: 1.5rem;
        color: #1a202c;
        font-size: 0.95rem;
        border: 1px solid #e2e8f0;
    }
    
    .stPlotlyChart {
        background: #ffffff;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        border: 1px solid #e2e8f0;
    }
    
    .stMarkdown hr {
        border: none;
        border-top: 2px solid #e2e8f0;
        margin: 2.5rem 0 2rem 0;
        opacity: 0.5;
    }
    
    /* Scrollbar styling */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f5f7fa;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #cbd5e0;
        border-radius: 4px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #a0aec0;
    }
    </style>
""", unsafe_allow_html=True)

# -----------------------
# Load Data from Views
# -----------------------

@st.cache_data
def load_monthly():
    return pd.read_sql("SELECT * FROM monthly_revenue", engine)

@st.cache_data
def load_category():
    return pd.read_sql("SELECT * FROM category_performance", engine)

@st.cache_data
def load_clv():
    return pd.read_sql("SELECT * FROM customer_clv LIMIT 20", engine)

monthly_df = load_monthly()
category_df = load_category()
clv_df = load_clv()

# -----------------------
# Header
# -----------------------

st.markdown("""
<div style='
    background: linear-gradient(135deg, #1b4965 0%, #2d6a8f 100%);
    padding: 2.5rem 2rem;
    border-radius: 12px;
    margin-bottom: 2rem;
    box-shadow: 0 4px 12px rgba(27, 73, 101, 0.15);
    display: flex;
    align-items: center;
    gap: 20px;
'>
    <div>
        <h1 style='color: #ffffff; font-size: 2rem; font-weight: 800; margin: 0; letter-spacing: -0.5px;'>E-Commerce Analytics</h1>
        <p style='color: #ffffff; font-size: 0.95rem; margin: 0.5rem 0 0 0; font-weight: 400;'>Real-time business insights & performance metrics</p>
    </div>
</div>
""", unsafe_allow_html=True)

# -----------------------
# KPI Section
# -----------------------



# KPIs
st.markdown("<h2>Key Metrics</h2>", unsafe_allow_html=True)
kpi_cols = st.columns(4)
with kpi_cols[0]:
    total_revenue = monthly_df["revenue"].sum()
    st.markdown(f"""
    <div style='
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
        padding: 24px 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        margin-bottom: 12px;
    '>
        <p style='font-size: 0.85rem; font-weight: 500; color: #000000; text-transform: uppercase; letter-spacing: 0.5px; margin: 0 0 10px 0;'>Total Revenue</p>
        <p style='font-size: 2rem; font-weight: 800; color: #000000; margin: 0;'>₹{total_revenue:,.0f}</p>
    </div>
    """, unsafe_allow_html=True)
with kpi_cols[1]:
    avg_monthly = monthly_df["revenue"].mean()
    st.markdown(f"""
    <div style='
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
        padding: 24px 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        margin-bottom: 12px;
    '>
        <p style='font-size: 0.85rem; font-weight: 500; color: #000000; text-transform: uppercase; letter-spacing: 0.5px; margin: 0 0 10px 0;'>Avg Monthly Revenue</p>
        <p style='font-size: 2rem; font-weight: 800; color: #000000; margin: 0;'>₹{avg_monthly:,.0f}</p>
    </div>
    """, unsafe_allow_html=True)
with kpi_cols[2]:
    total_months = monthly_df.shape[0]
    st.markdown(f"""
    <div style='
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
        padding: 24px 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        margin-bottom: 12px;
    '>
        <p style='font-size: 0.85rem; font-weight: 500; color: #000000; text-transform: uppercase; letter-spacing: 0.5px; margin: 0 0 10px 0;'>Active Months</p>
        <p style='font-size: 2rem; font-weight: 800; color: #000000; margin: 0;'>{total_months}</p>
    </div>
    """, unsafe_allow_html=True)
with kpi_cols[3]:
    top_customers = clv_df.shape[0]
    st.markdown(f"""
    <div style='
        background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
        padding: 24px 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        margin-bottom: 12px;
    '>
        <p style='font-size: 0.85rem; font-weight: 500; color: #000000; text-transform: uppercase; letter-spacing: 0.5px; margin: 0 0 10px 0;'>Top Customers</p>
        <p style='font-size: 2rem; font-weight: 800; color: #000000; margin: 0;'>{top_customers}</p>
    </div>
    """, unsafe_allow_html=True)
st.markdown("<hr>", unsafe_allow_html=True)

# -----------------------
# Charts Section
# -----------------------



st.markdown("<h2>Monthly Revenue Trend</h2>", unsafe_allow_html=True)
fig_monthly = go.Figure()
fig_monthly.add_trace(go.Scatter(
    x=monthly_df["month"],
    y=monthly_df["revenue"],
    mode='lines+markers',
    name='Revenue',
    line=dict(color='#1b4965', width=3),
    marker=dict(size=10, color='#1b4965', line=dict(width=2, color='#ffffff')),
    fill='tozeroy',
    fillcolor='rgba(27, 73, 101, 0.08)',
    hovertemplate='<b>%{x}</b><br>₹%{y:,.0f}<extra></extra>'
))
fig_monthly.update_layout(
    hovermode='x unified',
    plot_bgcolor='#ffffff',
    paper_bgcolor='#ffffff',
    margin=dict(l=50, r=20, t=20, b=50),
    height=380,
    xaxis_title="Month",
    yaxis_title="Revenue (₹)",
    font=dict(family="Inter, sans-serif", size=12, color="#000000"),
    showlegend=False,
    xaxis=dict(showgrid=True, gridcolor='#e2e8f0', gridwidth=1, color="#000000"),
    yaxis=dict(showgrid=True, gridcolor='#e2e8f0', gridwidth=1, color="#000000")
)
st.plotly_chart(fig_monthly, use_container_width=True)

st.markdown("<h2>Category Performance</h2>", unsafe_allow_html=True)
fig_category = go.Figure()
fig_category.add_trace(go.Bar(
    x=category_df["category"],
    y=category_df["revenue"],
    marker=dict(
        color=category_df["revenue"],
        colorscale=[[0, '#cbd5e0'], [1, '#1b4965']],
        showscale=False,
        line=dict(width=0)
    ),
    text=['₹' + f'{x:,.0f}' for x in category_df["revenue"]],
    textposition='outside',
    hovertemplate='<b>%{x}</b><br>₹%{y:,.0f}<extra></extra>'
))
fig_category.update_layout(
    plot_bgcolor='#ffffff',
    paper_bgcolor='#ffffff',
    margin=dict(l=50, r=20, t=20, b=50),
    height=380,
    xaxis_title="Category",
    yaxis_title="Revenue (₹)",
    font=dict(family="Inter, sans-serif", size=12, color="#000000"),
    showlegend=False,
    xaxis=dict(showgrid=False, color="#000000"),
    yaxis=dict(showgrid=True, gridcolor='#e2e8f0', gridwidth=1, color="#000000")
)
st.plotly_chart(fig_category, use_container_width=True)
st.markdown("<hr>", unsafe_allow_html=True)

# -----------------------
# Top Customers Table
# -----------------------



# Table
st.markdown("<h2>Top Customers <span style='font-size:0.85rem; color:#000000; font-weight: 500;'>(Customer Lifetime Value)</span></h2>", unsafe_allow_html=True)
display_clv = clv_df.copy()
st.dataframe(
    display_clv,
    use_container_width=True,
    height=400,
    hide_index=True
)

# -----------------------
# Footer
# -----------------------



st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("""
    <div style='
        text-align: center;
        color: #000000;
        font-size: 0.9rem;
        margin-top: 2.5rem;
        padding: 1.5rem;
        background: linear-gradient(135deg, #f5f7fa 0%, #edf2f7 100%);
        border-top: 1px solid #e2e8f0;
        border-radius: 8px;
    '>
        Last updated: Real-time data from database &nbsp;|&nbsp; <b>E-Commerce Analytics Dashboard</b>
    </div>
""", unsafe_allow_html=True)