import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# Page configuration - MUST be first Streamlit command
st.set_page_config(
    page_title="Shopping Analytics Dashboard",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# DARK MODE CSS - Stunning dark theme
st.markdown("""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');
    
    /* Global styling for dark mode */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Main container - Dark background */
    .main {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
    }
    
    /* Custom title with neon glow */
    .main-title {
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #60a5fa 0%, #a78bfa 50%, #ec4899 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        padding: 1.5rem 0;
        animation: fadeInDown 1s ease-in;
        letter-spacing: -1px;
        text-shadow: 0 0 30px rgba(96, 165, 250, 0.5);
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Subtitle */
    .subtitle {
        text-align: center;
        font-size: 1.3rem;
        color: #94a3b8;
        margin-bottom: 3rem;
        font-weight: 300;
    }
    
    /* Enhanced metric cards - Dark glass effect */
    div[data-testid="stMetricValue"] {
        font-size: 2.5rem;
        font-weight: 700;
        color: #f1f5f9;
    }
    
    div[data-testid="stMetricLabel"] {
        color: #94a3b8 !important;
    }
    
    div[data-testid="stMetricDelta"] {
        font-size: 0.9rem;
    }
    
    div[data-testid="metric-container"] {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.8) 0%, rgba(15, 23, 42, 0.9) 100%);
        backdrop-filter: blur(10px);
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5), 0 0 20px rgba(96, 165, 250, 0.1);
        border: 1px solid rgba(96, 165, 250, 0.2);
        transition: all 0.3s ease;
    }
    
    div[data-testid="metric-container"]:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(0, 0, 0, 0.6), 0 0 30px rgba(96, 165, 250, 0.3);
        border-color: rgba(96, 165, 250, 0.5);
    }
    
    /* Neon gradient sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e293b 0%, #0f172a 100%);
        border-right: 2px solid rgba(96, 165, 250, 0.2);
        box-shadow: 2px 0 30px rgba(0, 0, 0, 0.5);
    }
    
    section[data-testid="stSidebar"] * {
        color: #e2e8f0 !important;
    }
    
    /* Custom tabs - Dark neon style */
    .stTabs [data-baseweb="tab-list"] {
        gap: 15px;
        background-color: transparent;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 60px;
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.6) 0%, rgba(15, 23, 42, 0.8) 100%);
        backdrop-filter: blur(10px);
        border-radius: 12px;
        padding: 15px 25px;
        font-weight: 600;
        font-size: 1rem;
        border: 2px solid rgba(96, 165, 250, 0.2);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
        transition: all 0.3s ease;
        color: #94a3b8;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(96, 165, 250, 0.4);
        border-color: rgba(96, 165, 250, 0.5);
    }
    
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
        color: white;
        border-color: #60a5fa;
        box-shadow: 0 6px 25px rgba(59, 130, 246, 0.5);
    }
    
    /* Button styling - Neon effect */
    .stButton > button {
        background: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        box-shadow: 0 4px 15px rgba(59, 130, 246, 0.5);
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 25px rgba(59, 130, 246, 0.7);
    }
    
    /* Section headers */
    h3 {
        color: #f1f5f9;
        font-weight: 700;
        font-size: 1.8rem;
        margin-top: 2rem;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 3rem 0;
        margin-top: 3rem;
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.8) 0%, rgba(15, 23, 42, 0.9) 100%);
        backdrop-filter: blur(10px);
        color: #e2e8f0;
        border-radius: 15px;
        border: 1px solid rgba(96, 165, 250, 0.3);
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5);
    }
    </style>
""", unsafe_allow_html=True)

# Animated header
st.markdown('<h1 class="main-title">🛍️ Shopping Analytics Hub</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Transform data into actionable insights • Real-time customer behavior analytics</p>', unsafe_allow_html=True)

# Load data with caching
@st.cache_data(show_spinner=False)
def load_data():
    df = pd.read_csv("archive/shopping_behavior_updated.csv")
    return df

try:
    # Show loading animation
    with st.spinner('🔄 Loading data...'):
        df = load_data()
    
    st.success(f"✅ Loaded {len(df):,} transactions from {df['Customer ID'].nunique():,} unique customers!")
    
    # Premium Sidebar
    with st.sidebar:
        st.markdown("### 🎯 Control Panel")
        st.markdown("---")
        
        # Filters
        st.markdown("#### 🏷️ Category")
        categories = ['All'] + sorted(df['Category'].unique().tolist())
        selected_category = st.selectbox("", categories, label_visibility="collapsed")
        
        st.markdown("#### 👤 Gender")
        genders = ['All'] + sorted(df['Gender'].unique().tolist())
        selected_gender = st.selectbox("", genders, label_visibility="collapsed")
        
        st.markdown("#### 🎂 Age")
        min_age, max_age = int(df['Age'].min()), int(df['Age'].max())
        age_range = st.slider("", min_age, max_age, (min_age, max_age), label_visibility="collapsed")
        
        st.markdown("#### 💳 Payment")
        payments = ['All'] + sorted(df['Payment Method'].unique().tolist())
        selected_payment = st.selectbox("", payments, label_visibility="collapsed")
        
        st.markdown("---")
        
        # Filter count
        filters_count = sum([
            selected_category != 'All',
            selected_gender != 'All', 
            age_range != (min_age, max_age),
            selected_payment != 'All'
        ])
        
        st.info(f"🔍 **{filters_count}** filters active")
        
        if st.button("🔄 Reset All", use_container_width=True):
            st.rerun()
    
    # Apply filters
    filtered_df = df.copy()
    if selected_category != 'All':
        filtered_df = filtered_df[filtered_df['Category'] == selected_category]
    if selected_gender != 'All':
        filtered_df = filtered_df[filtered_df['Gender'] == selected_gender]
    filtered_df = filtered_df[
        (filtered_df['Age'] >= age_range[0]) & 
        (filtered_df['Age'] <= age_range[1])
    ]
    if selected_payment != 'All':
        filtered_df = filtered_df[filtered_df['Payment Method'] == selected_payment]
    
    # KPI Metrics
    st.markdown("### 📊 Key Metrics")
    col1, col2, col3, col4 = st.columns(4)
    
    total_revenue = filtered_df['Purchase Amount (USD)'].sum()
    avg_order = filtered_df['Purchase Amount (USD)'].mean()
    customers = filtered_df['Customer ID'].nunique()
    orders = len(filtered_df)
    
    with col1:
        st.metric("💰 Total Revenue", f"${total_revenue:,.0f}")
    with col2:
        st.metric("📈 Avg Order Value", f"${avg_order:.2f}")
    with col3:
        st.metric("👥 Unique Customers", f"{customers:,}")
    with col4:
        st.metric("🛒 Total Orders", f"{orders:,}")
    
    # Quick Insights
    st.markdown("### 💡 Insights")
    c1, c2, c3, c4 = st.columns(4)
    
    with c1:
        top_cat = filtered_df.groupby('Category')['Purchase Amount (USD)'].sum().idxmax()
        st.info(f"**Top Category**\n{top_cat}")
    
    with c2:
        peak_age = filtered_df.groupby('Age')['Purchase Amount (USD)'].mean().idxmax()
        st.success(f"**Peak Age**\n{int(peak_age)}")
    
    with c3:
        top_payment = filtered_df['Payment Method'].mode()[0]
        st.warning(f"**Popular Payment**\n{top_payment}")
    
    with c4:
        top_gender = filtered_df.groupby('Gender')['Purchase Amount (USD)'].sum().idxmax()
        st.error(f"**Top Spender**\n{top_gender}")
    
    # Demographics
    st.markdown("### 👥 Demographics")
    d1, d2 = st.columns(2)
    
    with d1:
        gender_dist = filtered_df['Gender'].value_counts()
        fig_pie = px.pie(values=gender_dist.values, names=gender_dist.index, 
                        title="Gender Distribution", hole=0.4)
        fig_pie.update_layout(height=350, font_size=12)
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with d2:
        filtered_df['Age_Group'] = pd.cut(filtered_df['Age'], 
                                        bins=[0,25,35,45,55,100], 
                                        labels=['18-25','26-35','36-45','46-55','55+'])
        age_dist = filtered_df['Age_Group'].value_counts().sort_index()
        fig_age = px.bar(x=age_dist.index, y=age_dist.values, 
                        title="Age Distribution")
        fig_age.update_layout(height=350)
        st.plotly_chart(fig_age, use_container_width=True)
    
    # Tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Categories", "📈 Trends", "🔍 Customers", "💳 Payments"])
    
    with tab1:
        category_data = filtered_df.groupby('Category').agg({
            'Purchase Amount (USD)': ['sum', 'count', 'mean']
        }).round(2)
        category_data.columns = ['Revenue', 'Orders', 'Avg']
        category_data = category_data.sort_values('Revenue', ascending=False)
        
        fig_cat = px.bar(category_data, x=category_data.index, y='Revenue',
                        title="Revenue by Category", text='Revenue')
        fig_cat.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
        fig_cat.update_layout(height=450, xaxis_tickangle=-45)
        st.plotly_chart(fig_cat, use_container_width=True)
        
        st.dataframe(category_data)
    
    with tab2:
        # Age vs Spending
        age_spending = filtered_df.groupby('Age')['Purchase Amount (USD)'].mean().reset_index()
        fig_trend = px.line(age_spending, x='Age', y='Purchase Amount (USD)',
                          title="Avg Spending by Age")
        fig_trend.update_layout(height=400)
        st.plotly_chart(fig_trend, use_container_width=True)
        
        # Heatmap
        heatmap_data = filtered_df.pivot_table(
            values='Purchase Amount (USD)', 
            index='Category', 
            columns='Gender', 
            aggfunc='sum'
        )
        fig_heat = px.imshow(heatmap_data, title="Revenue Heatmap", aspect="auto")
        st.plotly_chart(fig_heat, use_container_width=True)
    
    with tab3:
        # RFM Analysis
        rfm = filtered_df.groupby('Customer ID').agg({
            'Purchase Amount (USD)': ['sum', 'count'],
            'Age': 'first'
        }).round(2)
        rfm.columns = ['Total_Spent', 'Orders', 'Age']
        rfm['RFM_Score'] = rfm['Total_Spent'].rank(pct=True) * 100
        
        fig_rfm = px.scatter(rfm.head(100), x='Orders', y='Total_Spent',
                           size='RFM_Score', title="Customer RFM Analysis")
        st.plotly_chart(fig_rfm, use_container_width=True)
        
        st.dataframe(rfm.sort_values('Total_Spent', ascending=False).head(10))
    
    with tab4:
        payment_data = filtered_df.groupby('Payment Method').agg({
            'Purchase Amount (USD)': ['sum', 'count']
        }).round(2)
        payment_data.columns = ['Revenue', 'Transactions']
        
        fig_pay = px.pie(values=payment_data['Revenue'], names=payment_data.index,
                        title="Revenue by Payment Method")
        st.plotly_chart(fig_pay, use_container_width=True)
        
        if 'Location' in filtered_df.columns:
            loc_data = filtered_df.groupby('Location')['Purchase Amount (USD)'].sum().sort_values(ascending=False)
            fig_loc = px.bar(x=loc_data.index, y=loc_data.values, 
                           title="Revenue by Location")
            st.plotly_chart(fig_loc, use_container_width=True)
    
    # Download
    csv = filtered_df.to_csv(index=False)
    st.download_button(
        "📥 Download Filtered Data",
        csv,
        f"shopping_data_{len(filtered_df):,}rows.csv",
        "text/csv"
    )
    
    # Footer
    st.markdown("""
        <div class="footer">
            <h3>🛍️ Shopping Analytics Hub</h3>
            <p>Advanced analytics • Powered by Streamlit + Plotly • Dark Edition 2026</p>
        </div>
    """, unsafe_allow_html=True)

except FileNotFoundError:
    st.error("❌ **File not found:** `archive/shopping_behavior_updated.csv`")
    st.info("**Download:** [Kaggle Dataset](https://www.kaggle.com/datasets/grandmaster07/shopping-behaviour-dataset)")
    st.code("""
    project/
    ├── app.py
    └── archive/
        └── shopping_behavior_updated.csv
    """)

except Exception as e:
    st.error(f"❌ Error: {str(e)}")
    st.info("Check your data file and try again.")
