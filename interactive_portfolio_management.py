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
    page_title="Portfolio Management Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

class PortfolioManager:
    def __init__(self):
        self.create_portfolio_data()
        self.create_benchmark_data()
        
    def create_portfolio_data(self):
        """Create sample portfolio with UNTR and Indonesian stocks"""
        
        # Portfolio holdings
        self.holdings = {
            'UNTR.JK': {
                'name': 'United Tractors Tbk',
                'shares': 50000,
                'avg_cost': 22500,
                'current_price': 25000,
                'sector': 'Mining & Heavy Equipment',
                'weight': 25.0,
                'dividend_yield': 4.2,
                'pe_ratio': 11.9,
                'market_cap': 95000000000000,
                'beta': 1.2
            },
            'BBCA.JK': {
                'name': 'Bank Central Asia Tbk',
                'shares': 25000,
                'avg_cost': 8200,
                'current_price': 8500,
                'sector': 'Banking',
                'weight': 15.0,
                'dividend_yield': 2.8,
                'pe_ratio': 14.2,
                'market_cap': 850000000000000,
                'beta': 0.9
            },
            'ASII.JK': {
                'name': 'Astra International Tbk',
                'shares': 30000,
                'avg_cost': 6800,
                'current_price': 7200,
                'sector': 'Automotive',
                'weight': 18.0,
                'dividend_yield': 3.5,
                'pe_ratio': 10.8,
                'market_cap': 320000000000000,
                'beta': 1.1
            },
            'TLKM.JK': {
                'name': 'Telkom Indonesia Tbk',
                'shares': 40000,
                'avg_cost': 4100,
                'current_price': 4250,
                'sector': 'Telecommunications',
                'weight': 12.0,
                'dividend_yield': 5.2,
                'pe_ratio': 12.1,
                'market_cap': 420000000000000,
                'beta': 0.8
            },
            'BBRI.JK': {
                'name': 'Bank Rakyat Indonesia Tbk',
                'shares': 35000,
                'avg_cost': 4800,
                'current_price': 5100,
                'sector': 'Banking',
                'weight': 13.0,
                'dividend_yield': 3.8,
                'pe_ratio': 11.5,
                'market_cap': 630000000000000,
                'beta': 1.0
            },
            'INDF.JK': {
                'name': 'Indofood Sukses Makmur Tbk',
                'shares': 20000,
                'avg_cost': 6200,
                'current_price': 6800,
                'sector': 'Consumer Goods',
                'weight': 9.5,
                'dividend_yield': 2.1,
                'pe_ratio': 16.8,
                'market_cap': 60000000000000,
                'beta': 0.7
            },
            'ICBP.JK': {
                'name': 'Indofood CBP Sukses Makmur',
                'shares': 15000,
                'avg_cost': 8900,
                'current_price': 9200,
                'sector': 'Consumer Goods',
                'weight': 7.5,
                'dividend_yield': 1.9,
                'pe_ratio': 18.2,
                'market_cap': 90000000000000,
                'beta': 0.6
            }
        }
        
        # Calculate portfolio metrics
        total_value = 0
        total_cost = 0
        
        for ticker, data in self.holdings.items():
            market_value = data['shares'] * data['current_price']
            cost_basis = data['shares'] * data['avg_cost']
            total_value += market_value
            total_cost += cost_basis
            
            # Add calculated fields
            data['market_value'] = market_value
            data['cost_basis'] = cost_basis
            data['unrealized_pnl'] = market_value - cost_basis
            data['return_pct'] = ((data['current_price'] / data['avg_cost']) - 1) * 100
        
        self.portfolio_value = total_value
        self.portfolio_cost = total_cost
        self.portfolio_pnl = total_value - total_cost
        self.portfolio_return = ((total_value / total_cost) - 1) * 100
        
        # Create DataFrame
        self.holdings_df = pd.DataFrame.from_dict(self.holdings, orient='index')
        self.holdings_df.index.name = 'Ticker'
        self.holdings_df = self.holdings_df.reset_index()
        
    def create_benchmark_data(self):
        """Create benchmark and performance data"""
        
        # Generate historical performance data
        dates = pd.date_range(start='2023-01-01', end='2024-12-31', freq='D')
        
        # Portfolio performance (with some outperformance)
        portfolio_returns = np.random.normal(0.0008, 0.018, len(dates))
        portfolio_returns[0] = 0  # Start at 0
        portfolio_cumulative = (1 + portfolio_returns).cumprod()
        
        # Benchmark (IHSG) performance
        benchmark_returns = np.random.normal(0.0006, 0.020, len(dates))
        benchmark_returns[0] = 0
        benchmark_cumulative = (1 + benchmark_returns).cumprod()
        
        # Add some correlation
        for i in range(1, len(dates)):
            benchmark_returns[i] = 0.7 * benchmark_returns[i] + 0.3 * portfolio_returns[i]
        
        benchmark_cumulative = (1 + benchmark_returns).cumprod()
        
        self.performance_data = pd.DataFrame({
            'Date': dates,
            'Portfolio': portfolio_cumulative,
            'IHSG_Benchmark': benchmark_cumulative,
            'Portfolio_Returns': portfolio_returns,
            'Benchmark_Returns': benchmark_returns
        })
        
        # Calculate performance metrics
        self.portfolio_metrics = {
            'total_return': (portfolio_cumulative[-1] - 1) * 100,
            'benchmark_return': (benchmark_cumulative[-1] - 1) * 100,
            'excess_return': ((portfolio_cumulative[-1] - 1) - (benchmark_cumulative[-1] - 1)) * 100,
            'volatility': portfolio_returns.std() * np.sqrt(252) * 100,
            'sharpe_ratio': (portfolio_returns.mean() * 252) / (portfolio_returns.std() * np.sqrt(252)),
            'max_drawdown': ((portfolio_cumulative / portfolio_cumulative.expanding().max()) - 1).min() * 100,
            'beta': np.corrcoef(portfolio_returns[1:], benchmark_returns[1:])[0,1],
            'alpha': (portfolio_returns.mean() - 0.05/252) - self.calculate_beta() * (benchmark_returns.mean() - 0.05/252)
        }
        
    def calculate_beta(self):
        """Calculate portfolio beta"""
        portfolio_ret = self.performance_data['Portfolio_Returns'][1:]
        benchmark_ret = self.performance_data['Benchmark_Returns'][1:]
        
        covariance = np.cov(portfolio_ret, benchmark_ret)[0,1]
        benchmark_variance = np.var(benchmark_ret)
        
        return covariance / benchmark_variance if benchmark_variance != 0 else 1.0

def create_portfolio_overview():
    """Create portfolio overview dashboard"""
    
    st.header("📊 Portfolio Overview")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Portfolio Value",
            f"IDR {portfolio.portfolio_value/1e9:.1f}B",
            f"{portfolio.portfolio_return:+.1f}%"
        )
    
    with col2:
        st.metric(
            "Total Return",
            f"{portfolio.portfolio_metrics['total_return']:.1f}%",
            f"vs {portfolio.portfolio_metrics['benchmark_return']:.1f}% benchmark"
        )
    
    with col3:
        st.metric(
            "Excess Return",
            f"{portfolio.portfolio_metrics['excess_return']:+.1f}%",
            f"Sharpe: {portfolio.portfolio_metrics['sharpe_ratio']:.2f}"
        )
    
    with col4:
        st.metric(
            "Max Drawdown",
            f"{portfolio.portfolio_metrics['max_drawdown']:.1f}%",
            f"Vol: {portfolio.portfolio_metrics['volatility']:.1f}%"
        )
    
    # Performance chart
    st.subheader("📈 Portfolio Performance vs Benchmark")
    
    fig_perf = go.Figure()
    
    fig_perf.add_trace(go.Scatter(
        x=portfolio.performance_data['Date'],
        y=(portfolio.performance_data['Portfolio'] - 1) * 100,
        mode='lines',
        name='Portfolio',
        line=dict(color='#1f77b4', width=2)
    ))
    
    fig_perf.add_trace(go.Scatter(
        x=portfolio.performance_data['Date'],
        y=(portfolio.performance_data['IHSG_Benchmark'] - 1) * 100,
        mode='lines',
        name='IHSG Benchmark',
        line=dict(color='#ff7f0e', width=2)
    ))
    
    fig_perf.update_layout(
        title='Cumulative Performance (%)',
        xaxis_title='Date',
        yaxis_title='Return (%)',
        height=400,
        legend=dict(x=0.02, y=0.98)
    )
    
    st.plotly_chart(fig_perf, use_container_width=True)
    
    # Holdings breakdown
    col1, col2 = st.columns(2)
    
    with col1:
        # Portfolio allocation pie chart
        fig_allocation = px.pie(
            portfolio.holdings_df,
            values='weight',
            names='Ticker',
            title='Portfolio Allocation (%)',
            hover_data=['name']
        )
        fig_allocation.update_traces(textposition='inside', textinfo='percent+label')
        fig_allocation.update_layout(height=400)
        st.plotly_chart(fig_allocation, use_container_width=True)
    
    with col2:
        # Sector allocation
        sector_allocation = portfolio.holdings_df.groupby('sector')['weight'].sum().reset_index()
        
        fig_sectors = px.bar(
            sector_allocation,
            x='sector',
            y='weight',
            title='Sector Allocation (%)',
            color='weight',
            color_continuous_scale='Blues'
        )
        fig_sectors.update_layout(height=400, showlegend=False)
        st.plotly_chart(fig_sectors, use_container_width=True)

def create_holdings_analysis():
    """Create detailed holdings analysis"""
    
    st.header("📋 Holdings Analysis")
    
    # Performance by holding
    st.subheader("🏆 Individual Stock Performance")
    
    # Sort by return
    holdings_sorted = portfolio.holdings_df.sort_values('return_pct', ascending=False)
    
    fig_returns = px.bar(
        holdings_sorted,
        x='Ticker',
        y='return_pct',
        color='return_pct',
        title='Stock Returns (%)',
        color_continuous_scale='RdYlGn',
        hover_data=['name', 'current_price', 'avg_cost']
    )
    
    fig_returns.add_hline(y=0, line_dash="dash", line_color="gray")
    fig_returns.update_layout(height=400)
    st.plotly_chart(fig_returns, use_container_width=True)
    
    # Detailed holdings table
    st.subheader("📊 Detailed Holdings")
    
    # Format the holdings data for display
    display_df = portfolio.holdings_df.copy()
    
    # Calculate additional metrics
    display_df['Market Value (M)'] = (display_df['market_value'] / 1e6).round(1)
    display_df['Cost Basis (M)'] = (display_df['cost_basis'] / 1e6).round(1)
    display_df['P&L (M)'] = (display_df['unrealized_pnl'] / 1e6).round(1)
    display_df['Return (%)'] = display_df['return_pct'].round(2)
    display_df['Weight (%)'] = display_df['weight'].round(1)
    display_df['Div Yield (%)'] = display_df['dividend_yield'].round(1)
    display_df['P/E'] = display_df['pe_ratio'].round(1)
    
    # Select columns for display
    table_df = display_df[['Ticker', 'name', 'shares', 'current_price', 'avg_cost',
                          'Market Value (M)', 'P&L (M)', 'Return (%)', 'Weight (%)',
                          'Div Yield (%)', 'P/E', 'sector']]
    
    # Style the dataframe
    def highlight_performance(val):
        if isinstance(val, (int, float)):
            if val > 0:
                return 'background-color: #d4edda'  # Light green
            elif val < 0:
                return 'background-color: #f8d7da'  # Light red
        return ''
    
    styled_df = table_df.style.applymap(highlight_performance, subset=['Return (%)', 'P&L (M)'])
    
    st.dataframe(styled_df, use_container_width=True, hide_index=True)
    
    # Risk metrics
    st.subheader("⚠️ Risk Analysis")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Concentration risk
        top_5_weight = portfolio.holdings_df.nlargest(5, 'weight')['weight'].sum()
        st.metric("Top 5 Concentration", f"{top_5_weight:.1f}%")
        
        if top_5_weight > 60:
            st.warning("⚠️ High concentration risk")
        else:
            st.success("✅ Diversified portfolio")
    
    with col2:
        # Beta analysis
        weighted_beta = (portfolio.holdings_df['beta'] * portfolio.holdings_df['weight'] / 100).sum()
        st.metric("Portfolio Beta", f"{weighted_beta:.2f}")
        
        if weighted_beta > 1.2:
            st.info("📈 High beta (more volatile)")
        elif weighted_beta < 0.8:
            st.info("📉 Low beta (less volatile)")
        else:
            st.success("⚖️ Balanced risk profile")
    
    with col3:
        # Dividend yield
        weighted_yield = (portfolio.holdings_df['dividend_yield'] * portfolio.holdings_df['weight'] / 100).sum()
        st.metric("Portfolio Yield", f"{weighted_yield:.1f}%")
        
        annual_dividends = sum([
            data['shares'] * data['current_price'] * data['dividend_yield'] / 100
            for data in portfolio.holdings.values()
        ])
        st.caption(f"Est. Annual Dividends: IDR {annual_dividends/1e6:.0f}M")

def create_risk_analytics():
    """Create risk analytics dashboard"""
    
    st.header("⚠️ Risk Analytics")
    
    # Risk decomposition
    st.subheader("📊 Risk Decomposition")
    
    # Value at Risk simulation
    returns_data = portfolio.performance_data['Portfolio_Returns'][1:]
    
    # Calculate VaR
    var_95 = np.percentile(returns_data, 5) * portfolio.portfolio_value
    var_99 = np.percentile(returns_data, 1) * portfolio.portfolio_value
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("1-Day VaR (95%)", f"IDR {abs(var_95)/1e6:.0f}M")
    
    with col2:
        st.metric("1-Day VaR (99%)", f"IDR {abs(var_99)/1e6:.0f}M")
    
    with col3:
        expected_shortfall = returns_data[returns_data <= np.percentile(returns_data, 5)].mean()
        st.metric("Expected Shortfall", f"{expected_shortfall*100:.2f}%")
    
    # Returns distribution
    fig_dist = px.histogram(
        x=returns_data * 100,
        nbins=50,
        title='Daily Returns Distribution (%)',
        labels={'x': 'Daily Return (%)', 'y': 'Frequency'}
    )
    
    fig_dist.add_vline(x=np.percentile(returns_data, 5) * 100, line_dash="dash", 
                      line_color="red", annotation_text="VaR 95%")
    fig_dist.add_vline(x=np.percentile(returns_data, 1) * 100, line_dash="dash", 
                      line_color="darkred", annotation_text="VaR 99%")
    
    fig_dist.update_layout(height=400)
    st.plotly_chart(fig_dist, use_container_width=True)
    
    # Sector risk exposure
    st.subheader("🏭 Sector Risk Exposure")
    
    sector_risk = portfolio.holdings_df.groupby('sector').agg({
        'weight': 'sum',
        'beta': lambda x: np.average(x, weights=portfolio.holdings_df.loc[x.index, 'weight']),
        'return_pct': 'mean'
    }).reset_index()
    
    fig_sector_risk = px.scatter(
        sector_risk,
        x='beta',
        y='return_pct',
        size='weight',
        color='sector',
        title='Sector Risk-Return Profile',
        labels={'beta': 'Sector Beta', 'return_pct': 'Sector Return (%)', 'weight': 'Weight (%)'}
    )
    fig_sector_risk.update_layout(height=400)
    st.plotly_chart(fig_sector_risk, use_container_width=True)
    
    # Correlation matrix
    st.subheader("🔗 Correlation Analysis")
    
    # Simulate correlation matrix for display
    tickers = portfolio.holdings_df['Ticker'].tolist()
    np.random.seed(42)  # For consistent results
    corr_matrix = np.random.uniform(0.3, 0.8, (len(tickers), len(tickers)))
    np.fill_diagonal(corr_matrix, 1.0)
    
    # Make symmetric
    corr_matrix = (corr_matrix + corr_matrix.T) / 2
    np.fill_diagonal(corr_matrix, 1.0)
    
    fig_corr = px.imshow(
        corr_matrix,
        x=tickers,
        y=tickers,
        color_continuous_scale='RdBu',
        title='Stock Correlation Matrix',
        aspect='auto'
    )
    fig_corr.update_layout(height=500)
    st.plotly_chart(fig_corr, use_container_width=True)

def create_performance_attribution():
    """Create performance attribution analysis"""
    
    st.header("🎯 Performance Attribution")
    
    # Attribution by stock
    st.subheader("📈 Stock Contribution to Returns")
    
    # Calculate contribution to portfolio return
    portfolio.holdings_df['contribution'] = (
        portfolio.holdings_df['weight'] / 100 * portfolio.holdings_df['return_pct']
    )
    
    fig_contrib = px.bar(
        portfolio.holdings_df.sort_values('contribution', ascending=True),
        x='contribution',
        y='Ticker',
        orientation='h',
        title='Contribution to Portfolio Return (%)',
        color='contribution',
        color_continuous_scale='RdYlGn',
        hover_data=['name', 'return_pct', 'weight']
    )
    fig_contrib.update_layout(height=400)
    st.plotly_chart(fig_contrib, use_container_width=True)
    
    # Attribution by sector
    st.subheader("🏭 Sector Attribution")
    
    sector_contrib = portfolio.holdings_df.groupby('sector').agg({
        'contribution': 'sum',
        'weight': 'sum',
        'return_pct': lambda x: np.average(x, weights=portfolio.holdings_df.loc[x.index, 'weight'])
    }).reset_index()
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_sector_contrib = px.bar(
            sector_contrib,
            x='sector',
            y='contribution',
            title='Sector Contribution to Returns (%)',
            color='contribution',
            color_continuous_scale='RdYlGn'
        )
        fig_sector_contrib.update_layout(height=400)
        st.plotly_chart(fig_sector_contrib, use_container_width=True)
    
    with col2:
        # Sector allocation vs benchmark (simulated)
        benchmark_weights = {
            'Banking': 20.0,
            'Mining & Heavy Equipment': 15.0,
            'Automotive': 12.0,
            'Telecommunications': 8.0,
            'Consumer Goods': 10.0
        }
        
        allocation_comparison = []
        for sector in sector_contrib['sector']:
            portfolio_weight = sector_contrib[sector_contrib['sector'] == sector]['weight'].iloc[0]
            benchmark_weight = benchmark_weights.get(sector, 5.0)
            
            allocation_comparison.append({
                'Sector': sector,
                'Portfolio': portfolio_weight,
                'Benchmark': benchmark_weight,
                'Active': portfolio_weight - benchmark_weight
            })
        
        alloc_df = pd.DataFrame(allocation_comparison)
        
        fig_allocation = px.bar(
            alloc_df,
            x='Sector',
            y=['Portfolio', 'Benchmark'],
            title='Sector Allocation vs Benchmark (%)',
            barmode='group'
        )
        fig_allocation.update_layout(height=400)
        st.plotly_chart(fig_allocation, use_container_width=True)
    
    # Performance metrics summary
    st.subheader("📊 Performance Summary")
    
    metrics_cols = st.columns(4)
    
    with metrics_cols[0]:
        st.metric("Alpha", f"{portfolio.portfolio_metrics['alpha']*252*100:.2f}%")
    
    with metrics_cols[1]:
        st.metric("Beta", f"{portfolio.portfolio_metrics['beta']:.2f}")
    
    with metrics_cols[2]:
        st.metric("Information Ratio", f"{portfolio.portfolio_metrics['excess_return']/portfolio.portfolio_metrics['volatility']:.2f}")
    
    with metrics_cols[3]:
        tracking_error = np.std((portfolio.performance_data['Portfolio_Returns'] - 
                               portfolio.performance_data['Benchmark_Returns'])[1:]) * np.sqrt(252) * 100
        st.metric("Tracking Error", f"{tracking_error:.1f}%")

def create_monitoring_alerts():
    """Create portfolio monitoring and alerts"""
    
    st.header("🚨 Portfolio Monitoring & Alerts")
    
    # Position sizing alerts
    st.subheader("⚖️ Position Sizing Alerts")
    
    alerts = []
    
    # Check for oversized positions
    for _, row in portfolio.holdings_df.iterrows():
        if row['weight'] > 30:
            alerts.append({
                'type': '🔴 HIGH',
                'message': f"{row['Ticker']} position ({row['weight']:.1f}%) exceeds 30% limit",
                'action': 'Consider reducing position size'
            })
        elif row['weight'] > 20:
            alerts.append({
                'type': '🟡 MEDIUM',
                'message': f"{row['Ticker']} position ({row['weight']:.1f}%) approaching 20% threshold",
                'action': 'Monitor position size'
            })
    
    # Check for underperformers
    for _, row in portfolio.holdings_df.iterrows():
        if row['return_pct'] < -15:
            alerts.append({
                'type': '🔴 HIGH',
                'message': f"{row['Ticker']} down {row['return_pct']:.1f}%",
                'action': 'Review investment thesis'
            })
        elif row['return_pct'] < -10:
            alerts.append({
                'type': '🟡 MEDIUM', 
                'message': f"{row['Ticker']} down {row['return_pct']:.1f}%",
                'action': 'Monitor closely'
            })
    
    # Check for high beta positions
    high_beta_stocks = portfolio.holdings_df[portfolio.holdings_df['beta'] > 1.5]
    if len(high_beta_stocks) > 0:
        total_high_beta_weight = high_beta_stocks['weight'].sum()
        alerts.append({
            'type': '🟡 MEDIUM',
            'message': f"High beta positions ({total_high_beta_weight:.1f}%) may increase volatility",
            'action': 'Consider rebalancing for risk management'
        })
    
    if alerts:
        for alert in alerts:
            if alert['type'].startswith('🔴'):
                st.error(f"{alert['type']} {alert['message']} - {alert['action']}")
            else:
                st.warning(f"{alert['type']} {alert['message']} - {alert['action']}")
    else:
        st.success("✅ No critical alerts. Portfolio within normal parameters.")
    
    # Performance tracking
    st.subheader("📊 Performance Tracking")
    
    # Rolling performance
    rolling_30d = portfolio.performance_data['Portfolio_Returns'].rolling(30).mean() * 252 * 100
    rolling_90d = portfolio.performance_data['Portfolio_Returns'].rolling(90).mean() * 252 * 100
    
    fig_rolling = go.Figure()
    
    fig_rolling.add_trace(go.Scatter(
        x=portfolio.performance_data['Date'],
        y=rolling_30d,
        mode='lines',
        name='30-Day Rolling Return',
        line=dict(color='blue', width=1)
    ))
    
    fig_rolling.add_trace(go.Scatter(
        x=portfolio.performance_data['Date'],
        y=rolling_90d,
        mode='lines',
        name='90-Day Rolling Return',
        line=dict(color='red', width=2)
    ))
    
    fig_rolling.update_layout(
        title='Rolling Annualized Returns (%)',
        xaxis_title='Date',
        yaxis_title='Annualized Return (%)',
        height=400
    )
    
    st.plotly_chart(fig_rolling, use_container_width=True)
    
    # Rebalancing suggestions
    st.subheader("⚖️ Rebalancing Recommendations")
    
    target_weights = {
        'UNTR.JK': 20.0,
        'BBCA.JK': 15.0,
        'ASII.JK': 15.0,
        'TLKM.JK': 12.0,
        'BBRI.JK': 13.0,
        'INDF.JK': 12.5,
        'ICBP.JK': 12.5
    }
    
    rebalance_data = []
    
    for _, row in portfolio.holdings_df.iterrows():
        current_weight = row['weight']
        target_weight = target_weights.get(row['Ticker'], 10.0)
        difference = current_weight - target_weight
        
        if abs(difference) > 2:  # Threshold for rebalancing
            action = "SELL" if difference > 0 else "BUY"
            amount = abs(difference) * portfolio.portfolio_value / 100
            
            rebalance_data.append({
                'Stock': row['Ticker'],
                'Current (%)': current_weight,
                'Target (%)': target_weight,
                'Difference (%)': difference,
                'Action': action,
                'Amount (M)': amount / 1e6
            })
    
    if rebalance_data:
        rebal_df = pd.DataFrame(rebalance_data)
        
        # Color code by action
        def color_action(val):
            if val == 'SELL':
                return 'background-color: #f8d7da'
            elif val == 'BUY':
                return 'background-color: #d4edda'
            return ''
        
        styled_rebal = rebal_df.style.applymap(color_action, subset=['Action'])
        st.dataframe(styled_rebal, use_container_width=True, hide_index=True)
    else:
        st.success("✅ Portfolio is well balanced. No rebalancing needed.")

def main():
    """Main portfolio dashboard"""
    
    # Title and navigation
    st.title("📊 Portfolio Management Dashboard")
    st.markdown("### Real-time Portfolio Monitoring & Analytics")
    st.markdown("---")
    
    # Sidebar filters and controls
    st.sidebar.title("🎛️ Dashboard Controls")
    
    # Time period selector
    time_period = st.sidebar.selectbox(
        "Performance Period:",
        ["1M", "3M", "6M", "YTD", "1Y", "2Y", "All"]
    )
    
    # Currency selector
    currency = st.sidebar.selectbox(
        "Display Currency:",
        ["IDR", "USD"]
    )
    
    # Navigation tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Portfolio Overview", "Holdings Analysis", "Risk Analytics", 
        "Performance Attribution", "Monitoring & Alerts"
    ])
    
    with tab1:
        create_portfolio_overview()
    
    with tab2:
        create_holdings_analysis()
    
    with tab3:
        create_risk_analytics()
    
    with tab4:
        create_performance_attribution()
    
    with tab5:
        create_monitoring_alerts()
    
    # Footer with data timestamp
    st.markdown("---")
    st.markdown(f"*Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} WIB*")

# Initialize portfolio manager
portfolio = PortfolioManager()

if __name__ == "__main__":
    main()