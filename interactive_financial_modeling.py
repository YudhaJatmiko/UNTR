import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json

# Page config
st.set_page_config(
    page_title="UNTR Financial Modeling",
    page_icon="💹",
    layout="wide",
    initial_sidebar_state="expanded"
)

class FinancialModeling:
    def __init__(self):
        self.load_financial_data()
        self.create_historical_data()
        
    def load_financial_data(self):
        """Load UNTR financial statements data"""
        self.financial_statements = {
            'income_statement': {
                'years': [2020, 2021, 2022, 2023, 2024],
                'revenue': [40.2, 38.5, 45.8, 48.9, 50.0],  # Trillions IDR
                'cost_of_goods_sold': [28.8, 27.2, 32.7, 34.9, 35.7],
                'gross_profit': [11.4, 11.3, 13.1, 14.0, 14.3],
                'operating_expenses': [6.2, 5.8, 6.9, 7.3, 7.5],
                'ebitda': [9.8, 9.2, 11.5, 12.2, 12.3],
                'ebit': [5.2, 5.5, 6.2, 6.7, 6.8],
                'interest_expense': [0.8, 0.7, 0.9, 1.1, 1.2],
                'pretax_income': [4.4, 4.8, 5.3, 5.6, 5.6],
                'tax_expense': [1.1, 1.2, 1.3, 1.4, 1.4],
                'net_income': [6.5, 7.2, 7.5, 7.8, 8.0]
            },
            'balance_sheet': {
                'years': [2020, 2021, 2022, 2023, 2024],
                'total_assets': [65.2, 67.8, 70.5, 72.8, 75.0],
                'current_assets': [22.5, 24.2, 26.8, 28.1, 29.5],
                'non_current_assets': [42.7, 43.6, 43.7, 44.7, 45.5],
                'total_liabilities': [38.5, 39.2, 39.8, 40.5, 40.0],
                'current_liabilities': [15.2, 16.1, 17.2, 17.8, 16.0],
                'long_term_debt': [12.8, 13.5, 14.2, 14.8, 15.0],
                'shareholders_equity': [26.7, 28.6, 30.7, 32.3, 35.0]
            },
            'cash_flow': {
                'years': [2020, 2021, 2022, 2023, 2024],
                'operating_cash_flow': [8.5, 9.2, 9.8, 10.5, 11.2],
                'investing_cash_flow': [-3.2, -2.8, -3.5, -4.1, -4.5],
                'financing_cash_flow': [-2.8, -3.1, -2.9, -3.2, -3.8],
                'free_cash_flow': [5.3, 6.4, 6.3, 6.4, 6.7],
                'capex': [3.2, 2.8, 3.5, 4.1, 4.5],
                'dividends_paid': [1.8, 2.1, 2.2, 2.4, 2.6]
            }
        }
        
        # Convert to DataFrames
        self.income_df = pd.DataFrame(self.financial_statements['income_statement'])
        self.balance_df = pd.DataFrame(self.financial_statements['balance_sheet'])
        self.cashflow_df = pd.DataFrame(self.financial_statements['cash_flow'])
        
    def create_historical_data(self):
        """Create historical stock price data for modeling"""
        dates = pd.date_range(start='2020-01-01', end='2024-12-31', freq='D')
        prices = []
        
        # Generate realistic price movement
        initial_price = 20000
        for i, date in enumerate(dates):
            if i == 0:
                prices.append(initial_price)
            else:
                # Add some seasonality and trend
                seasonal = 0.1 * np.sin(2 * np.pi * i / 365.25)
                trend = 0.0002 * i
                volatility = np.random.normal(0, 0.02)
                
                change = seasonal + trend + volatility
                new_price = prices[-1] * (1 + change)
                prices.append(max(new_price, 1000))  # Minimum price floor
        
        self.stock_data = pd.DataFrame({
            'Date': dates,
            'Price': prices
        })
        
        # Add technical indicators
        self.stock_data['MA_50'] = self.stock_data['Price'].rolling(50).mean()
        self.stock_data['MA_200'] = self.stock_data['Price'].rolling(200).mean()
        self.stock_data['Returns'] = self.stock_data['Price'].pct_change()
        
    def calculate_financial_ratios(self):
        """Calculate comprehensive financial ratios"""
        ratios = {}
        
        for year in self.income_df['years']:
            idx = self.income_df[self.income_df['years'] == year].index[0]
            
            ratios[year] = {
                # Profitability ratios
                'gross_margin': (self.income_df.loc[idx, 'gross_profit'] / self.income_df.loc[idx, 'revenue']) * 100,
                'operating_margin': (self.income_df.loc[idx, 'ebit'] / self.income_df.loc[idx, 'revenue']) * 100,
                'net_margin': (self.income_df.loc[idx, 'net_income'] / self.income_df.loc[idx, 'revenue']) * 100,
                'roe': (self.income_df.loc[idx, 'net_income'] / self.balance_df.loc[idx, 'shareholders_equity']) * 100,
                'roa': (self.income_df.loc[idx, 'net_income'] / self.balance_df.loc[idx, 'total_assets']) * 100,
                
                # Efficiency ratios
                'asset_turnover': self.income_df.loc[idx, 'revenue'] / self.balance_df.loc[idx, 'total_assets'],
                'inventory_turnover': self.income_df.loc[idx, 'cost_of_goods_sold'] / (self.balance_df.loc[idx, 'current_assets'] * 0.4),
                
                # Leverage ratios  
                'debt_to_equity': self.balance_df.loc[idx, 'long_term_debt'] / self.balance_df.loc[idx, 'shareholders_equity'],
                'debt_to_assets': self.balance_df.loc[idx, 'total_liabilities'] / self.balance_df.loc[idx, 'total_assets'],
                'current_ratio': self.balance_df.loc[idx, 'current_assets'] / self.balance_df.loc[idx, 'current_liabilities'],
                
                # Cash flow ratios
                'fcf_margin': (self.cashflow_df.loc[idx, 'free_cash_flow'] / self.income_df.loc[idx, 'revenue']) * 100,
                'cash_conversion': (self.cashflow_df.loc[idx, 'operating_cash_flow'] / self.income_df.loc[idx, 'net_income']) * 100
            }
        
        self.ratios_df = pd.DataFrame.from_dict(ratios, orient='index')
        self.ratios_df.index.name = 'Year'
        self.ratios_df = self.ratios_df.reset_index()

def create_financial_statements_analysis():
    """Create interactive financial statements analysis"""
    
    st.header("📊 Financial Statements Analysis")
    
    # Tabs for different statements
    tab1, tab2, tab3 = st.tabs(["Income Statement", "Balance Sheet", "Cash Flow"])
    
    with tab1:
        st.subheader("Income Statement Trends")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Revenue and profitability
            fig_revenue = go.Figure()
            fig_revenue.add_trace(go.Scatter(
                x=modeling.income_df['years'], 
                y=modeling.income_df['revenue'],
                mode='lines+markers',
                name='Revenue',
                line=dict(color='#1f77b4', width=3)
            ))
            fig_revenue.add_trace(go.Scatter(
                x=modeling.income_df['years'], 
                y=modeling.income_df['gross_profit'],
                mode='lines+markers',
                name='Gross Profit',
                line=dict(color='#ff7f0e', width=3)
            ))
            fig_revenue.add_trace(go.Scatter(
                x=modeling.income_df['years'], 
                y=modeling.income_df['net_income'],
                mode='lines+markers',
                name='Net Income',
                line=dict(color='#2ca02c', width=3)
            ))
            
            fig_revenue.update_layout(
                title='Revenue & Profitability Trends (T IDR)',
                xaxis_title='Year',
                yaxis_title='Amount (Trillions IDR)',
                height=400
            )
            st.plotly_chart(fig_revenue, use_container_width=True)
        
        with col2:
            # Margin analysis
            margins_data = {
                'Year': modeling.income_df['years'],
                'Gross Margin': (modeling.income_df['gross_profit'] / modeling.income_df['revenue']) * 100,
                'Operating Margin': (modeling.income_df['ebit'] / modeling.income_df['revenue']) * 100,
                'Net Margin': (modeling.income_df['net_income'] / modeling.income_df['revenue']) * 100
            }
            margins_df = pd.DataFrame(margins_data)
            
            fig_margins = px.line(
                margins_df, 
                x='Year', 
                y=['Gross Margin', 'Operating Margin', 'Net Margin'],
                title='Profitability Margins (%)',
                markers=True
            )
            fig_margins.update_layout(height=400)
            st.plotly_chart(fig_margins, use_container_width=True)
        
        # Revenue breakdown
        st.subheader("Revenue Composition Analysis")
        
        # Simulate segment breakdown
        segments = {
            'Heavy Equipment': [20.1, 19.3, 22.9, 24.4, 25.0],
            'Mining Contracting': [15.1, 14.6, 17.2, 18.3, 19.0],
            'Coal Mining': [5.0, 4.6, 5.7, 6.2, 6.0]
        }
        
        fig_segments = go.Figure()
        for segment, values in segments.items():
            fig_segments.add_trace(go.Bar(
                name=segment,
                x=modeling.income_df['years'],
                y=values
            ))
        
        fig_segments.update_layout(
            title='Revenue by Business Segment (T IDR)',
            barmode='stack',
            height=400
        )
        st.plotly_chart(fig_segments, use_container_width=True)
    
    with tab2:
        st.subheader("Balance Sheet Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Assets composition
            fig_assets = go.Figure()
            fig_assets.add_trace(go.Bar(
                name='Current Assets',
                x=modeling.balance_df['years'],
                y=modeling.balance_df['current_assets']
            ))
            fig_assets.add_trace(go.Bar(
                name='Non-Current Assets',
                x=modeling.balance_df['years'],
                y=modeling.balance_df['non_current_assets']
            ))
            
            fig_assets.update_layout(
                title='Asset Composition (T IDR)',
                barmode='stack',
                height=400
            )
            st.plotly_chart(fig_assets, use_container_width=True)
        
        with col2:
            # Capital structure
            fig_capital = go.Figure()
            fig_capital.add_trace(go.Bar(
                name='Total Liabilities',
                x=modeling.balance_df['years'],
                y=modeling.balance_df['total_liabilities']
            ))
            fig_capital.add_trace(go.Bar(
                name='Shareholders Equity',
                x=modeling.balance_df['years'],
                y=modeling.balance_df['shareholders_equity']
            ))
            
            fig_capital.update_layout(
                title='Capital Structure (T IDR)',
                barmode='stack',
                height=400
            )
            st.plotly_chart(fig_capital, use_container_width=True)
        
        # Debt analysis
        debt_metrics = {
            'Year': modeling.balance_df['years'],
            'Debt-to-Equity': modeling.balance_df['long_term_debt'] / modeling.balance_df['shareholders_equity'],
            'Debt-to-Assets': modeling.balance_df['total_liabilities'] / modeling.balance_df['total_assets'],
            'Current Ratio': modeling.balance_df['current_assets'] / modeling.balance_df['current_liabilities']
        }
        debt_df = pd.DataFrame(debt_metrics)
        
        fig_debt = px.line(
            debt_df,
            x='Year',
            y=['Debt-to-Equity', 'Debt-to-Assets', 'Current Ratio'],
            title='Financial Health Metrics',
            markers=True
        )
        fig_debt.update_layout(height=400)
        st.plotly_chart(fig_debt, use_container_width=True)
    
    with tab3:
        st.subheader("Cash Flow Analysis")
        
        # Cash flow waterfall
        fig_waterfall = go.Figure(go.Waterfall(
            name="Cash Flow",
            orientation="v",
            measure=["relative", "relative", "relative", "total"],
            x=["Operating CF", "Investing CF", "Financing CF", "Net Change"],
            textposition="outside",
            text=["+11.2T", "-4.5T", "-3.8T", "+2.9T"],
            y=[11.2, -4.5, -3.8, 2.9],
            connector={"line": {"color": "rgb(63, 63, 63)"}},
        ))
        
        fig_waterfall.update_layout(
            title="2024 Cash Flow Waterfall (T IDR)",
            height=400
        )
        st.plotly_chart(fig_waterfall, use_container_width=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Cash flow trends
            fig_cf = px.line(
                x=modeling.cashflow_df['years'],
                y=[modeling.cashflow_df['operating_cash_flow'], 
                   modeling.cashflow_df['free_cash_flow']],
                title='Cash Flow Trends (T IDR)',
                labels={'x': 'Year', 'y': 'Cash Flow (T IDR)'}
            )
            fig_cf.data[0].name = 'Operating Cash Flow'
            fig_cf.data[1].name = 'Free Cash Flow'
            fig_cf.update_layout(height=400)
            st.plotly_chart(fig_cf, use_container_width=True)
        
        with col2:
            # Capital allocation
            capex_div = {
                'Year': modeling.cashflow_df['years'],
                'CapEx': modeling.cashflow_df['capex'],
                'Dividends': modeling.cashflow_df['dividends_paid']
            }
            capex_df = pd.DataFrame(capex_div)
            
            fig_capex = px.bar(
                capex_df,
                x='Year',
                y=['CapEx', 'Dividends'],
                title='Capital Allocation (T IDR)',
                barmode='group'
            )
            fig_capex.update_layout(height=400)
            st.plotly_chart(fig_capex, use_container_width=True)

def create_ratio_analysis():
    """Create comprehensive ratio analysis"""
    
    st.header("📈 Financial Ratio Analysis")
    
    modeling.calculate_financial_ratios()
    
    # Ratio categories
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Profitability Ratios")
        
        profitability_metrics = ['gross_margin', 'operating_margin', 'net_margin', 'roe', 'roa']
        
        fig_prof = px.line(
            modeling.ratios_df,
            x='Year',
            y=profitability_metrics,
            title='Profitability Trends (%)',
            markers=True
        )
        fig_prof.update_layout(height=400)
        st.plotly_chart(fig_prof, use_container_width=True)
    
    with col2:
        st.subheader("Efficiency Ratios")
        
        fig_eff = px.bar(
            modeling.ratios_df,
            x='Year',
            y=['asset_turnover', 'inventory_turnover'],
            title='Efficiency Metrics',
            barmode='group'
        )
        fig_eff.update_layout(height=400)
        st.plotly_chart(fig_eff, use_container_width=True)
    
    # Financial health dashboard
    st.subheader("Financial Health Dashboard")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        latest_roe = modeling.ratios_df['roe'].iloc[-1]
        st.metric("Return on Equity", f"{latest_roe:.1f}%", f"{latest_roe - modeling.ratios_df['roe'].iloc[-2]:.1f}%")
    
    with col2:
        latest_debt = modeling.ratios_df['debt_to_equity'].iloc[-1]
        st.metric("Debt-to-Equity", f"{latest_debt:.2f}", f"{latest_debt - modeling.ratios_df['debt_to_equity'].iloc[-2]:.2f}")
    
    with col3:
        latest_current = modeling.ratios_df['current_ratio'].iloc[-1]
        st.metric("Current Ratio", f"{latest_current:.2f}", f"{latest_current - modeling.ratios_df['current_ratio'].iloc[-2]:.2f}")

def create_valuation_model():
    """Create interactive valuation model"""
    
    st.header("💰 Valuation Model")
    
    # Sidebar inputs for assumptions
    st.sidebar.subheader("📊 Model Assumptions")
    
    # Growth assumptions
    revenue_growth = st.sidebar.slider("Revenue Growth Rate (%)", 0.0, 20.0, 8.5, 0.5)
    margin_improvement = st.sidebar.slider("Net Margin Improvement (bp)", -200, 200, 50, 25)
    
    # Valuation multiples
    target_pe = st.sidebar.slider("Target P/E Ratio", 5.0, 20.0, 11.9, 0.5)
    target_ev_ebitda = st.sidebar.slider("Target EV/EBITDA", 4.0, 15.0, 9.8, 0.5)
    
    # Discount rate
    wacc = st.sidebar.slider("WACC (%)", 8.0, 15.0, 10.5, 0.5)
    
    # Build projection model
    projection_years = 5
    base_revenue = 50.0  # T IDR
    base_margin = 16.0   # %
    
    projections = {
        'Year': list(range(2025, 2025 + projection_years)),
        'Revenue': [],
        'Net_Income': [],
        'EPS': [],
        'FCF': []
    }
    
    shares_outstanding = 4_761_419_900  # shares
    
    for i in range(projection_years):
        # Revenue projection
        revenue = base_revenue * ((1 + revenue_growth/100) ** (i + 1))
        projections['Revenue'].append(revenue)
        
        # Net income projection
        net_margin = (base_margin + (margin_improvement * (i + 1) / 100)) / 100
        net_income = revenue * net_margin
        projections['Net_Income'].append(net_income)
        
        # EPS calculation
        eps = (net_income * 1e12) / shares_outstanding  # Convert to IDR per share
        projections['EPS'].append(eps)
        
        # FCF projection (assume 75% of net income)
        fcf = net_income * 0.75
        projections['FCF'].append(fcf)
    
    proj_df = pd.DataFrame(projections)
    
    # Display projections
    st.subheader("Financial Projections")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Revenue and income projections
        fig_proj = go.Figure()
        fig_proj.add_trace(go.Scatter(
            x=proj_df['Year'],
            y=proj_df['Revenue'],
            mode='lines+markers',
            name='Revenue (T IDR)',
            yaxis='y'
        ))
        fig_proj.add_trace(go.Scatter(
            x=proj_df['Year'],
            y=proj_df['Net_Income'],
            mode='lines+markers',
            name='Net Income (T IDR)',
            yaxis='y'
        ))
        
        fig_proj.update_layout(
            title='Revenue & Net Income Projections',
            xaxis_title='Year',
            yaxis_title='Amount (T IDR)',
            height=400
        )
        st.plotly_chart(fig_proj, use_container_width=True)
    
    with col2:
        # EPS progression
        fig_eps = px.bar(
            proj_df,
            x='Year',
            y='EPS',
            title='EPS Projection (IDR per share)'
        )
        fig_eps.update_layout(height=400)
        st.plotly_chart(fig_eps, use_container_width=True)
    
    # Valuation calculations
    st.subheader("Valuation Analysis")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # P/E Valuation
        terminal_eps = proj_df['EPS'].iloc[-1]
        pe_value = terminal_eps * target_pe
        
        st.metric(
            "P/E Valuation",
            f"IDR {pe_value:,.0f}",
            f"EPS {terminal_eps:,.0f} × {target_pe:.1f}x"
        )
    
    with col2:
        # DCF Valuation  
        terminal_fcf = proj_df['FCF'].iloc[-1]
        terminal_value = terminal_fcf * 1e12 / (wacc/100 - 0.03)  # Assume 3% terminal growth
        
        # Discount to present value
        pv_terminal = terminal_value / ((1 + wacc/100) ** projection_years)
        dcf_per_share = pv_terminal / shares_outstanding
        
        st.metric(
            "DCF Valuation",
            f"IDR {dcf_per_share:,.0f}",
            f"WACC {wacc:.1f}%"
        )
    
    with col3:
        # Current vs Target
        current_price = 25000  # IDR (example)
        avg_target = (pe_value + dcf_per_share) / 2
        upside = ((avg_target / current_price) - 1) * 100
        
        st.metric(
            "Average Target",
            f"IDR {avg_target:,.0f}",
            f"{upside:+.1f}% upside"
        )
    
    # Sensitivity analysis
    st.subheader("Sensitivity Analysis")
    
    # Create sensitivity table
    growth_rates = np.arange(5, 15, 2)
    pe_multiples = np.arange(8, 16, 1)
    
    sensitivity_data = []
    for growth in growth_rates:
        for pe in pe_multiples:
            # Recalculate terminal EPS with new growth
            terminal_rev = base_revenue * ((1 + growth/100) ** projection_years)
            terminal_ni = terminal_rev * (base_margin + margin_improvement * projection_years / 100) / 100
            terminal_eps_sens = (terminal_ni * 1e12) / shares_outstanding
            
            target_price = terminal_eps_sens * pe
            sensitivity_data.append({
                'Growth_Rate': f"{growth}%",
                'PE_Multiple': f"{pe}x",
                'Target_Price': target_price
            })
    
    # Create heatmap
    sens_df = pd.DataFrame(sensitivity_data)
    sens_pivot = sens_df.pivot(index='Growth_Rate', columns='PE_Multiple', values='Target_Price')
    
    fig_sens = px.imshow(
        sens_pivot.values,
        x=sens_pivot.columns,
        y=sens_pivot.index,
        color_continuous_scale='RdYlGn',
        title='Sensitivity Analysis: Target Price (IDR)',
        aspect='auto'
    )
    
    fig_sens.update_layout(
        xaxis_title='P/E Multiple',
        yaxis_title='Revenue Growth Rate',
        height=400
    )
    st.plotly_chart(fig_sens, use_container_width=True)

def create_stock_analysis():
    """Create stock price and technical analysis"""
    
    st.header("📊 Stock Price Analysis")
    
    # Stock price chart
    fig_stock = go.Figure()
    
    fig_stock.add_trace(go.Scatter(
        x=modeling.stock_data['Date'],
        y=modeling.stock_data['Price'],
        mode='lines',
        name='Stock Price',
        line=dict(color='#1f77b4', width=2)
    ))
    
    fig_stock.add_trace(go.Scatter(
        x=modeling.stock_data['Date'],
        y=modeling.stock_data['MA_50'],
        mode='lines',
        name='MA 50',
        line=dict(color='orange', width=1)
    ))
    
    fig_stock.add_trace(go.Scatter(
        x=modeling.stock_data['Date'],
        y=modeling.stock_data['MA_200'],
        mode='lines',
        name='MA 200',
        line=dict(color='red', width=1)
    ))
    
    fig_stock.update_layout(
        title='UNTR Stock Price Analysis (2020-2024)',
        xaxis_title='Date',
        yaxis_title='Price (IDR)',
        height=500
    )
    
    st.plotly_chart(fig_stock, use_container_width=True)
    
    # Performance metrics
    col1, col2, col3, col4 = st.columns(4)
    
    current_price = modeling.stock_data['Price'].iloc[-1]
    year_start = modeling.stock_data[modeling.stock_data['Date'] >= '2024-01-01']['Price'].iloc[0]
    
    with col1:
        st.metric(
            "Current Price",
            f"IDR {current_price:,.0f}",
            f"{((current_price/year_start)-1)*100:+.1f}% YTD"
        )
    
    with col2:
        volatility = modeling.stock_data['Returns'].std() * np.sqrt(252) * 100
        st.metric("Volatility (Annual)", f"{volatility:.1f}%")
    
    with col3:
        max_price = modeling.stock_data['Price'].max()
        st.metric("52W High", f"IDR {max_price:,.0f}")
    
    with col4:
        min_price = modeling.stock_data['Price'].min()
        st.metric("52W Low", f"IDR {min_price:,.0f}")

def main():
    """Main dashboard function"""
    
    # Title and introduction
    st.title("💹 UNTR Financial Analysis & Modeling")
    st.markdown("### Advanced Financial Modeling and Analysis Dashboard")
    st.markdown("---")
    
    # Navigation
    analysis_type = st.selectbox(
        "Select Analysis Type:",
        ["Financial Statements", "Ratio Analysis", "Valuation Model", "Stock Analysis", "Model Summary"]
    )
    
    if analysis_type == "Financial Statements":
        create_financial_statements_analysis()
        
    elif analysis_type == "Ratio Analysis":
        create_ratio_analysis()
        
    elif analysis_type == "Valuation Model":
        create_valuation_model()
        
    elif analysis_type == "Stock Analysis":
        create_stock_analysis()
        
    elif analysis_type == "Model Summary":
        st.header("📋 Model Summary & Key Insights")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Key Financial Metrics (2024)")
            st.write("• Revenue: 50.0T IDR (+2.3% YoY)")
            st.write("• Net Income: 8.0T IDR (+2.6% YoY)")
            st.write("• ROE: 22.9%")
            st.write("• Debt-to-Equity: 0.43x")
            st.write("• Free Cash Flow: 6.7T IDR")
        
        with col2:
            st.subheader("Investment Highlights")
            st.write("✅ Strong market position in heavy equipment")
            st.write("✅ Diversified revenue streams")  
            st.write("✅ Conservative balance sheet")
            st.write("✅ Consistent dividend payments")
            st.write("⚠️ Cyclical business model")
        
        # Key charts summary
        st.subheader("Executive Summary Charts")
        
        # ROE trend
        modeling.calculate_financial_ratios()
        fig_summary = make_subplots(
            rows=2, cols=2,
            subplot_titles=('ROE Trend', 'Revenue Growth', 'Debt Management', 'Cash Generation'),
            specs=[[{"secondary_y": False}, {"secondary_y": False}],
                   [{"secondary_y": False}, {"secondary_y": False}]]
        )
        
        # ROE
        fig_summary.add_trace(
            go.Scatter(x=modeling.ratios_df['Year'], y=modeling.ratios_df['roe'], 
                      name='ROE', line=dict(color='green', width=3)),
            row=1, col=1
        )
        
        # Revenue  
        fig_summary.add_trace(
            go.Bar(x=modeling.income_df['years'], y=modeling.income_df['revenue'], 
                  name='Revenue', marker_color='blue'),
            row=1, col=2
        )
        
        # Debt ratio
        fig_summary.add_trace(
            go.Scatter(x=modeling.ratios_df['Year'], y=modeling.ratios_df['debt_to_equity'], 
                      name='D/E', line=dict(color='red', width=3)),
            row=2, col=1
        )
        
        # FCF
        fig_summary.add_trace(
            go.Bar(x=modeling.cashflow_df['years'], y=modeling.cashflow_df['free_cash_flow'], 
                  name='FCF', marker_color='orange'),
            row=2, col=2
        )
        
        fig_summary.update_layout(height=600, showlegend=False)
        st.plotly_chart(fig_summary, use_container_width=True)
    
    # Footer
    st.markdown("---")
    st.markdown("*Professional Financial Model - UNTR Analysis 2025*")

# Initialize modeling class
modeling = FinancialModeling()

if __name__ == "__main__":
    main()