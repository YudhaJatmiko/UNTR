#%%
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
import json
from datetime import datetime

# Page config
st.set_page_config(
    page_title="UNTR Benchmarking Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

class InteractiveBenchmarking:
    def __init__(self):
        self.load_data()
        
    def load_data(self):
        """Load financial data for UNTR and peers"""
        self.companies_data = {
            'UNTR': {
                'name': 'United Tractors Tbk',
                'sector': 'Mining & Heavy Equipment',
                'market_cap': 95.0,
                'pe_ratio': 11.9,
                'pb_ratio': 2.7,
                'ps_ratio': 1.9,
                'roe': 22.9,
                'roa': 10.7,
                'debt_equity': 0.43,
                'profit_margin': 16.0,
                'dividend_yield': 4.2,
                'revenue_growth': 8.5,
                'ebitda_margin': 24.5,
                'current_ratio': 1.85,
                'quick_ratio': 1.25,
                'ev_ebitda': 9.8,
                'fcf_yield': 6.3,
                'gross_margin': 28.5
            },
            'PTBA': {
                'name': 'Bukit Asam Tbk',
                'sector': 'Coal Mining',
                'market_cap': 85.0,
                'pe_ratio': 8.5,
                'pb_ratio': 2.1,
                'ps_ratio': 1.4,
                'roe': 24.7,
                'roa': 15.2,
                'debt_equity': 0.31,
                'profit_margin': 18.5,
                'dividend_yield': 6.1,
                'revenue_growth': 12.3,
                'ebitda_margin': 32.1,
                'current_ratio': 2.45,
                'quick_ratio': 1.85,
                'ev_ebitda': 6.2,
                'fcf_yield': 8.9,
                'gross_margin': 35.2
            },
            'ADRO': {
                'name': 'Adaro Energy Tbk',
                'sector': 'Coal Mining',
                'market_cap': 120.0,
                'pe_ratio': 6.2,
                'pb_ratio': 1.8,
                'ps_ratio': 1.1,
                'roe': 29.1,
                'roa': 18.5,
                'debt_equity': 0.55,
                'profit_margin': 25.2,
                'dividend_yield': 8.5,
                'revenue_growth': 15.7,
                'ebitda_margin': 38.9,
                'current_ratio': 1.95,
                'quick_ratio': 1.35,
                'ev_ebitda': 4.8,
                'fcf_yield': 12.1,
                'gross_margin': 42.8
            },
            'ITMG': {
                'name': 'Indo Tambangraya Megah',
                'sector': 'Coal Mining',
                'market_cap': 45.0,
                'pe_ratio': 5.8,
                'pb_ratio': 1.4,
                'ps_ratio': 0.9,
                'roe': 24.1,
                'roa': 16.8,
                'debt_equity': 0.28,
                'profit_margin': 22.8,
                'dividend_yield': 12.3,
                'revenue_growth': 18.2,
                'ebitda_margin': 35.7,
                'current_ratio': 2.85,
                'quick_ratio': 2.15,
                'ev_ebitda': 4.2,
                'fcf_yield': 15.8,
                'gross_margin': 38.9
            },
            'MDKA': {
                'name': 'Merdeka Copper Gold',
                'sector': 'Copper/Gold Mining',
                'market_cap': 25.0,
                'pe_ratio': 15.2,
                'pb_ratio': 3.1,
                'ps_ratio': 2.8,
                'roe': 20.4,
                'roa': 12.1,
                'debt_equity': 0.67,
                'profit_margin': 12.1,
                'dividend_yield': 2.8,
                'revenue_growth': 5.2,
                'ebitda_margin': 18.9,
                'current_ratio': 1.45,
                'quick_ratio': 0.95,
                'ev_ebitda': 12.5,
                'fcf_yield': 4.1,
                'gross_margin': 22.3
            }
        }
        
        # Create DataFrame
        self.df = pd.DataFrame.from_dict(self.companies_data, orient='index')
        self.df.index.name = 'Ticker'
        self.df = self.df.reset_index()

def create_valuation_comparison():
    """Create interactive valuation comparison charts"""
    
    st.header("📈 Valuation Metrics Comparison")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # P/E Ratio Comparison
        fig_pe = px.bar(
            benchmark.df, 
            x='Ticker', 
            y='pe_ratio',
            color='Ticker',
            title='P/E Ratio Comparison',
            labels={'pe_ratio': 'P/E Ratio', 'Ticker': 'Company'},
            color_discrete_map={'UNTR': '#FF6B6B', 'PTBA': '#4ECDC4', 
                              'ADRO': '#45B7D1', 'ITMG': '#96CEB4', 'MDKA': '#FECA57'}
        )
        fig_pe.update_layout(showlegend=False, height=400)
        fig_pe.add_hline(y=benchmark.df['pe_ratio'].mean(), line_dash="dash", 
                        annotation_text=f"Average: {benchmark.df['pe_ratio'].mean():.1f}")
        st.plotly_chart(fig_pe, use_container_width=True)
    
    with col2:
        # P/B Ratio Comparison
        fig_pb = px.bar(
            benchmark.df, 
            x='Ticker', 
            y='pb_ratio',
            color='Ticker',
            title='P/B Ratio Comparison',
            labels={'pb_ratio': 'P/B Ratio', 'Ticker': 'Company'},
            color_discrete_map={'UNTR': '#FF6B6B', 'PTBA': '#4ECDC4', 
                              'ADRO': '#45B7D1', 'ITMG': '#96CEB4', 'MDKA': '#FECA57'}
        )
        fig_pb.update_layout(showlegend=False, height=400)
        fig_pb.add_hline(y=benchmark.df['pb_ratio'].mean(), line_dash="dash",
                        annotation_text=f"Average: {benchmark.df['pb_ratio'].mean():.1f}")
        st.plotly_chart(fig_pb, use_container_width=True)
    
    # EV/EBITDA vs FCF Yield Scatter
    st.subheader("📊 Valuation vs Cash Generation Matrix")
    fig_scatter = px.scatter(
        benchmark.df,
        x='ev_ebitda',
        y='fcf_yield',
        size='market_cap',
        color='Ticker',
        hover_name='name',
        title='EV/EBITDA vs Free Cash Flow Yield',
        labels={'ev_ebitda': 'EV/EBITDA', 'fcf_yield': 'FCF Yield (%)', 'market_cap': 'Market Cap (B IDR)'}
    )
    fig_scatter.update_traces(marker=dict(sizemode='area', sizeref=2.*max(benchmark.df['market_cap'])/(40.**2)))
    fig_scatter.update_layout(height=500)
    st.plotly_chart(fig_scatter, use_container_width=True)

def create_profitability_analysis():
    """Create profitability comparison charts"""
    
    st.header("💰 Profitability Analysis")
    
    # Profitability metrics radar chart
    metrics = ['roe', 'roa', 'profit_margin', 'ebitda_margin', 'gross_margin']
    
    fig = go.Figure()
    
    for ticker in benchmark.df['Ticker']:
        company_data = benchmark.df[benchmark.df['Ticker'] == ticker]
        values = [company_data[metric].iloc[0] for metric in metrics]
        values.append(values[0])  # Close the radar chart
        
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=metrics + [metrics[0]],
            fill='toself',
            name=ticker,
            line_color=px.colors.qualitative.Set1[benchmark.df[benchmark.df['Ticker'] == ticker].index[0]]
        ))
    
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, max(benchmark.df[metrics].max())]
            )),
        showlegend=True,
        title="Profitability Metrics Comparison (Radar Chart)",
        height=600
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Margin comparison
    col1, col2 = st.columns(2)
    
    with col1:
        fig_margins = px.bar(
            benchmark.df,
            x='Ticker',
            y=['profit_margin', 'ebitda_margin', 'gross_margin'],
            title='Margin Comparison (%)',
            barmode='group'
        )
        fig_margins.update_layout(height=400)
        st.plotly_chart(fig_margins, use_container_width=True)
    
    with col2:
        fig_returns = px.bar(
            benchmark.df,
            x='Ticker',
            y=['roe', 'roa'],
            title='Return Metrics (%)',
            barmode='group'
        )
        fig_returns.update_layout(height=400)
        st.plotly_chart(fig_returns, use_container_width=True)

def create_financial_health_dashboard():
    """Create financial health comparison"""
    
    st.header("🏥 Financial Health Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Debt-to-Equity
        fig_de = px.bar(
            benchmark.df,
            x='Ticker',
            y='debt_equity',
            color='debt_equity',
            title='Debt-to-Equity Ratio',
            color_continuous_scale='RdYlGn_r'
        )
        fig_de.add_hline(y=0.5, line_dash="dash", annotation_text="Conservative Threshold: 0.5")
        fig_de.update_layout(height=400)
        st.plotly_chart(fig_de, use_container_width=True)
    
    with col2:
        # Liquidity ratios
        fig_liquidity = px.bar(
            benchmark.df,
            x='Ticker',
            y=['current_ratio', 'quick_ratio'],
            title='Liquidity Ratios',
            barmode='group'
        )
        fig_liquidity.add_hline(y=1.0, line_dash="dash", annotation_text="Minimum Threshold: 1.0")
        fig_liquidity.update_layout(height=400)
        st.plotly_chart(fig_liquidity, use_container_width=True)
    
    # Comprehensive health score
    st.subheader("📊 Financial Health Score Matrix")
    
    # Calculate health scores
    health_scores = []
    for _, row in benchmark.df.iterrows():
        score = 0
        # Lower D/E is better
        score += 20 if row['debt_equity'] < 0.5 else 10 if row['debt_equity'] < 1.0 else 0
        # Higher current ratio is better
        score += 20 if row['current_ratio'] > 2.0 else 10 if row['current_ratio'] > 1.5 else 0
        # Higher ROE is better
        score += 20 if row['roe'] > 20 else 10 if row['roe'] > 15 else 0
        # Higher FCF yield is better
        score += 20 if row['fcf_yield'] > 8 else 10 if row['fcf_yield'] > 5 else 0
        # Lower P/E is better
        score += 20 if row['pe_ratio'] < 8 else 10 if row['pe_ratio'] < 12 else 0
        
        health_scores.append(score)
    
    benchmark.df['health_score'] = health_scores
    
    fig_health = px.bar(
        benchmark.df,
        x='Ticker',
        y='health_score',
        color='health_score',
        title='Overall Financial Health Score (0-100)',
        color_continuous_scale='RdYlGn',
        text='health_score'
    )
    fig_health.update_traces(texttemplate='%{text}', textposition='outside')
    fig_health.update_layout(height=400)
    st.plotly_chart(fig_health, use_container_width=True)

def create_peer_comparison_table():
    """Create interactive peer comparison table"""
    
    st.header("📋 Detailed Peer Comparison Table")
    
    # Select metrics to display
    all_metrics = ['market_cap', 'pe_ratio', 'pb_ratio', 'ps_ratio', 'roe', 'roa', 
                  'debt_equity', 'profit_margin', 'dividend_yield', 'revenue_growth',
                  'ebitda_margin', 'fcf_yield', 'current_ratio']
    
    selected_metrics = st.multiselect(
        "Select metrics to compare:",
        all_metrics,
        default=['pe_ratio', 'pb_ratio', 'roe', 'debt_equity', 'profit_margin', 'dividend_yield']
    )
    
    if selected_metrics:
        display_df = benchmark.df[['Ticker', 'name', 'sector'] + selected_metrics].copy()
        
        # Format the dataframe for better display
        for col in selected_metrics:
            if col in ['pe_ratio', 'pb_ratio', 'ps_ratio', 'debt_equity', 'current_ratio', 'quick_ratio']:
                display_df[col] = display_df[col].round(2)
            elif col in ['market_cap']:
                display_df[col] = display_df[col].astype(str) + 'B'
            else:
                display_df[col] = display_df[col].round(1).astype(str) + '%'
        
        # Style the dataframe
        def highlight_untr(row):
            return ['background-color: #FFE5E5' if row.name == 0 else '' for _ in row]
        
        styled_df = display_df.style.apply(highlight_untr, axis=1)
        st.dataframe(styled_df, use_container_width=True, hide_index=True)
        
        # Statistical summary
        st.subheader("📈 Statistical Summary")
        col1, col2, col3 = st.columns(3)
        
        numeric_cols = [col for col in selected_metrics if col in benchmark.df.select_dtypes(include=[np.number]).columns]
        
        with col1:
            st.metric("Metrics Analyzed", len(selected_metrics))
            
        with col2:
            untr_rank = {}
            for metric in numeric_cols:
                if metric in ['pe_ratio', 'pb_ratio', 'ps_ratio', 'debt_equity']:
                    # Lower is better
                    rank = (benchmark.df[metric] <= benchmark.df[benchmark.df['Ticker'] == 'UNTR'][metric].iloc[0]).sum()
                else:
                    # Higher is better
                    rank = (benchmark.df[metric] >= benchmark.df[benchmark.df['Ticker'] == 'UNTR'][metric].iloc[0]).sum()
                untr_rank[metric] = rank
            
            avg_rank = np.mean(list(untr_rank.values()))
            st.metric("UNTR Average Rank", f"{avg_rank:.1f}/5")
            
        with col3:
            # Best performing metric for UNTR
            untr_row = benchmark.df[benchmark.df['Ticker'] == 'UNTR']
            best_metric = None
            best_percentile = 0
            
            for metric in numeric_cols:
                if metric in ['pe_ratio', 'pb_ratio', 'ps_ratio', 'debt_equity']:
                    percentile = (benchmark.df[metric] >= untr_row[metric].iloc[0]).sum() / len(benchmark.df)
                else:
                    percentile = (benchmark.df[metric] <= untr_row[metric].iloc[0]).sum() / len(benchmark.df)
                
                if percentile > best_percentile:
                    best_percentile = percentile
                    best_metric = metric
                    
            st.metric("Best Metric", best_metric.replace('_', ' ').title() if best_metric else "N/A")

def main():
    """Main dashboard function"""
    
    # Title and introduction
    st.title("🏭 UNTR Peer Benchmarking Dashboard")
    st.markdown("### Professional Financial Analysis & Benchmarking")
    st.markdown("---")
    
    # Sidebar controls
    st.sidebar.title("🎛️ Dashboard Controls")
    
    analysis_type = st.sidebar.selectbox(
        "Select Analysis Type:",
        ["Overview", "Valuation Metrics", "Profitability Analysis", "Financial Health", "Detailed Comparison"]
    )
    
    # Company selector
    selected_companies = st.sidebar.multiselect(
        "Select companies to analyze:",
        benchmark.df['Ticker'].tolist(),
        default=benchmark.df['Ticker'].tolist()
    )
    
    # Filter data based on selection
    if selected_companies:
        benchmark.df = benchmark.df[benchmark.df['Ticker'].isin(selected_companies)]
    
    # Show analysis based on selection
    if analysis_type == "Overview":
        st.header("📊 Market Overview")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                "Companies Analyzed", 
                len(benchmark.df),
                f"Market Cap: ${benchmark.df['market_cap'].sum():.1f}B"
            )
        
        with col2:
            untr_data = benchmark.df[benchmark.df['Ticker'] == 'UNTR']
            if not untr_data.empty:
                st.metric(
                    "UNTR Market Cap", 
                    f"${untr_data['market_cap'].iloc[0]:.1f}B",
                    f"Rank: {(benchmark.df['market_cap'] >= untr_data['market_cap'].iloc[0]).sum()}/5"
                )
        
        with col3:
            avg_pe = benchmark.df['pe_ratio'].mean()
            st.metric(
                "Average P/E", 
                f"{avg_pe:.1f}x",
                f"Range: {benchmark.df['pe_ratio'].min():.1f}-{benchmark.df['pe_ratio'].max():.1f}"
            )
        
        with col4:
            avg_roe = benchmark.df['roe'].mean()
            st.metric(
                "Average ROE", 
                f"{avg_roe:.1f}%",
                f"Range: {benchmark.df['roe'].min():.1f}-{benchmark.df['roe'].max():.1f}%"
            )
        
        # Market cap vs performance scatter
        fig = px.scatter(
            benchmark.df,
            x='market_cap',
            y='roe',
            size='pe_ratio',
            color='Ticker',
            hover_name='name',
            title='Market Cap vs ROE Performance',
            labels={'market_cap': 'Market Cap (B IDR)', 'roe': 'ROE (%)', 'pe_ratio': 'P/E Ratio'}
        )
        fig.update_layout(height=500)
        st.plotly_chart(fig, use_container_width=True)
        
    elif analysis_type == "Valuation Metrics":
        create_valuation_comparison()
        
    elif analysis_type == "Profitability Analysis":
        create_profitability_analysis()
        
    elif analysis_type == "Financial Health":
        create_financial_health_dashboard()
        
    elif analysis_type == "Detailed Comparison":
        create_peer_comparison_table()
    
    # Footer
    st.markdown("---")
    st.markdown("*Data as of August 2025. For professional use only.*")

# Initialize the benchmark class
benchmark = InteractiveBenchmarking()

if __name__ == "__main__":
    main()
# %%
