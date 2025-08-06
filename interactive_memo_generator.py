import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from datetime import datetime
import json
from io import BytesIO
import base64

# Page config
st.set_page_config(
    page_title="UNTR Investment Memo Generator",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

class InvestmentMemoGenerator:
    def __init__(self):
        self.load_company_data()
        self.memo_templates = self.get_memo_templates()
        
    def load_company_data(self):
        """Load comprehensive UNTR data"""
        self.company_data = {
            'basic_info': {
                'name': 'PT United Tractors Tbk',
                'ticker': 'UNTR.JK',
                'sector': 'Mining & Heavy Equipment',
                'industry': 'Heavy Machinery & Coal Mining',
                'market_cap': 95_000_000_000_000,  # IDR
                'enterprise_value': 110_000_000_000_000,  # IDR
                'employees': 25_000,
                'founded': 1972,
                'headquarters': 'Jakarta, Indonesia',
                'listing_date': '1989-09-19',
                'website': 'www.unitedtractors.com'
            },
            'financial_metrics': {
                'revenue_ttm': 50_000_000_000_000,  # IDR
                'revenue_growth': 8.5,  # %
                'gross_profit': 14_300_000_000_000,  # IDR
                'ebitda': 12_300_000_000_000,  # IDR
                'net_income': 8_000_000_000_000,  # IDR
                'eps': 1680,  # IDR per share
                'book_value_per_share': 7350,  # IDR
                'free_cash_flow': 6_700_000_000_000,  # IDR
                'dividend_per_share': 425,  # IDR
                'shares_outstanding': 4_761_419_900
            },
            'valuation_ratios': {
                'pe_ratio': 11.9,
                'pb_ratio': 2.7,
                'ps_ratio': 1.9,
                'ev_ebitda': 8.9,
                'div_yield': 4.2,
                'fcf_yield': 6.3,
                'peg_ratio': 1.4
            },
            'profitability': {
                'gross_margin': 28.6,
                'operating_margin': 13.6,
                'net_margin': 16.0,
                'roe': 22.9,
                'roa': 10.7,
                'roic': 18.5
            },
            'financial_health': {
                'current_ratio': 1.85,
                'quick_ratio': 1.25,
                'debt_to_equity': 0.43,
                'debt_to_assets': 0.53,
                'interest_coverage': 5.7,
                'cash_ratio': 0.45
            },
            'business_segments': {
                'Heavy Equipment': {
                    'revenue': 25_000_000_000_000,
                    'percentage': 50.0,
                    'growth': 7.2
                },
                'Mining Contracting': {
                    'revenue': 19_000_000_000_000, 
                    'percentage': 38.0,
                    'growth': 12.8
                },
                'Coal Mining': {
                    'revenue': 6_000_000_000_000,
                    'percentage': 12.0,
                    'growth': 3.5
                }
            },
            'competitive_advantages': [
                'Market leader in Indonesian heavy equipment distribution',
                'Exclusive partnerships with global OEMs (Komatsu, UD Trucks)',
                'Extensive service network across Indonesia',
                'Integrated mining operations providing cash flow stability',
                'Strong government relationships and project track record',
                'Experienced management team with industry expertise'
            ],
            'risk_factors': [
                'Cyclical nature of mining and construction industries',
                'Dependence on commodity price fluctuations', 
                'Environmental regulations affecting coal mining operations',
                'Competition from Chinese heavy equipment manufacturers',
                'Currency fluctuation impact on imported equipment',
                'Economic slowdown affecting infrastructure spending'
            ],
            'esg_factors': {
                'environmental': 'Committed to sustainable mining practices and equipment efficiency',
                'social': 'Strong employee development programs and community engagement',
                'governance': 'Professional board structure with independent directors'
            }
        }
        
        # Peer comparison data
        self.peer_data = {
            'PTBA': {'name': 'Bukit Asam', 'pe': 8.5, 'roe': 24.7, 'margin': 18.5},
            'ADRO': {'name': 'Adaro Energy', 'pe': 6.2, 'roe': 29.1, 'margin': 25.2},
            'ITMG': {'name': 'Indo Tambangraya', 'pe': 5.8, 'roe': 24.1, 'margin': 22.8},
            'MDKA': {'name': 'Merdeka Copper', 'pe': 15.2, 'roe': 20.4, 'margin': 12.1}
        }
    
    def get_memo_templates(self):
        """Return different memo templates"""
        return {
            'Comprehensive': 'Full detailed investment memo',
            'Executive Summary': 'Concise high-level overview', 
            'Pitch Deck': 'Presentation-ready slides format',
            'Risk Assessment': 'Focus on risk analysis',
            'Valuation Focus': 'Detailed valuation analysis'
        }

def create_executive_summary():
    """Generate executive summary section"""
    
    st.header("📋 Executive Summary")
    
    # Key metrics dashboard
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Market Cap", 
            "95.0T IDR",
            "Leading Position"
        )
    
    with col2:
        st.metric(
            "P/E Ratio",
            "11.9x", 
            "Reasonable Valuation"
        )
    
    with col3:
        st.metric(
            "ROE",
            "22.9%",
            "Strong Returns"
        )
    
    with col4:
        st.metric(
            "Dividend Yield",
            "4.2%",
            "Attractive Income"
        )
    
    # Investment thesis
    st.subheader("🎯 Investment Thesis")
    
    thesis_points = [
        "**Market Leadership**: Dominant position in Indonesian heavy equipment market with 40%+ market share",
        "**Diversified Business Model**: Balanced revenue streams across equipment sales, mining contracting, and coal production",
        "**Infrastructure Beneficiary**: Well-positioned to benefit from Indonesia's continued infrastructure development",
        "**Strong Financial Position**: Conservative balance sheet with consistent cash generation and dividend payments",
        "**Attractive Valuation**: Trading at reasonable multiple relative to growth prospects and peer group"
    ]
    
    for point in thesis_points:
        st.write(f"• {point}")
    
    # Quick financial snapshot
    st.subheader("📊 Financial Snapshot")
    
    # Create a summary chart
    metrics = ['Revenue', 'EBITDA', 'Net Income', 'Free Cash Flow']
    values = [50.0, 12.3, 8.0, 6.7]  # T IDR
    
    fig_snapshot = px.bar(
        x=metrics,
        y=values,
        title='Key Financial Metrics (TTM, Trillions IDR)',
        color=values,
        color_continuous_scale='Blues'
    )
    fig_snapshot.update_layout(height=300, showlegend=False)
    st.plotly_chart(fig_snapshot, use_container_width=True)

def create_business_analysis():
    """Generate detailed business analysis"""
    
    st.header("🏭 Business Analysis")
    
    # Business segments
    st.subheader("Business Segment Breakdown")
    
    segments_df = pd.DataFrame.from_dict(memo.company_data['business_segments'], orient='index')
    segments_df = segments_df.reset_index()
    segments_df.columns = ['Segment', 'Revenue', 'Percentage', 'Growth']
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Revenue by segment pie chart
        fig_pie = px.pie(
            segments_df,
            values='Percentage',
            names='Segment',
            title='Revenue Distribution by Segment (%)',
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig_pie.update_layout(height=300)
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        # Segment growth rates
        fig_growth = px.bar(
            segments_df,
            x='Segment',
            y='Growth',
            title='Segment Growth Rates (%)',
            color='Growth',
            color_continuous_scale='RdYlGn'
        )
        fig_growth.update_layout(height=300)
        st.plotly_chart(fig_growth, use_container_width=True)
    
    # Competitive advantages
    st.subheader("🏆 Competitive Advantages")
    
    advantages_cols = st.columns(2)
    
    with advantages_cols[0]:
        st.write("**Market Position:**")
        for adv in memo.company_data['competitive_advantages'][:3]:
            st.write(f"✅ {adv}")
    
    with advantages_cols[1]:
        st.write("**Operational Excellence:**")
        for adv in memo.company_data['competitive_advantages'][3:]:
            st.write(f"✅ {adv}")
    
    # Market opportunity
    st.subheader("🌟 Market Opportunity")
    
    market_data = {
        'Factor': ['Infrastructure Spending', 'Mining Production', 'Equipment Replacement', 'Digitalization'],
        'Impact': ['High', 'Medium', 'Medium', 'High'],
        'Timeline': ['2025-2030', '2025-2027', '2024-2026', '2024-2028'],
        'Opportunity_Size': [15, 8, 5, 10]  # Billions USD
    }
    
    market_df = pd.DataFrame(market_data)
    
    fig_opportunity = px.scatter(
        market_df,
        x='Timeline',
        y='Opportunity_Size',
        size='Opportunity_Size',
        color='Impact',
        hover_name='Factor',
        title='Market Opportunity Analysis (Billion USD)',
        size_max=50
    )
    fig_opportunity.update_layout(height=400)
    st.plotly_chart(fig_opportunity, use_container_width=True)

def create_financial_analysis():
    """Generate financial analysis section"""
    
    st.header("💰 Financial Analysis")
    
    # Profitability analysis
    st.subheader("📈 Profitability Metrics")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Margin comparison
        margins = {
            'Metric': ['Gross Margin', 'Operating Margin', 'Net Margin'],
            'UNTR': [28.6, 13.6, 16.0],
            'Industry Avg': [32.1, 15.2, 18.4]
        }
        margins_df = pd.DataFrame(margins)
        
        fig_margins = px.bar(
            margins_df,
            x='Metric',
            y=['UNTR', 'Industry Avg'],
            title='Profitability Margins (%)',
            barmode='group'
        )
        fig_margins.update_layout(height=300)
        st.plotly_chart(fig_margins, use_container_width=True)
    
    with col2:
        # Return metrics
        returns = {
            'Metric': ['ROE', 'ROA', 'ROIC'],
            'UNTR': [22.9, 10.7, 18.5],
            'Peer Average': [25.1, 15.7, 20.2]
        }
        returns_df = pd.DataFrame(returns)
        
        fig_returns = px.bar(
            returns_df,
            x='Metric', 
            y=['UNTR', 'Peer Average'],
            title='Return Metrics (%)',
            barmode='group'
        )
        fig_returns.update_layout(height=300)
        st.plotly_chart(fig_returns, use_container_width=True)
    
    with col3:
        # Efficiency metrics
        efficiency_data = {
            'Metric': ['Asset Turnover', 'Inventory Turnover', 'Receivables Days'],
            'Value': [0.67, 8.5, 45],
            'Benchmark': [0.75, 9.2, 38]
        }
        eff_df = pd.DataFrame(efficiency_data)
        
        # Display as metrics
        st.write("**Efficiency Analysis**")
        for _, row in eff_df.iterrows():
            delta = row['Value'] - row['Benchmark']
            st.metric(row['Metric'], f"{row['Value']:.1f}", f"{delta:+.1f}")
    
    # Financial health scorecard
    st.subheader("🏥 Financial Health Scorecard")
    
    health_metrics = {
        'Category': ['Liquidity', 'Leverage', 'Coverage', 'Profitability', 'Efficiency'],
        'Score': [85, 75, 80, 78, 70],  # Out of 100
        'Status': ['Strong', 'Good', 'Good', 'Good', 'Fair']
    }
    
    health_df = pd.DataFrame(health_metrics)
    
    fig_health = px.bar(
        health_df,
        x='Category',
        y='Score',
        color='Score',
        title='Financial Health Scorecard (0-100)',
        color_continuous_scale='RdYlGn',
        text='Status'
    )
    fig_health.update_traces(textposition='outside')
    fig_health.update_layout(height=400)
    st.plotly_chart(fig_health, use_container_width=True)
    
    # Cash flow analysis
    st.subheader("💵 Cash Flow Analysis")
    
    cf_data = {
        'Year': [2020, 2021, 2022, 2023, 2024],
        'Operating CF': [8.5, 9.2, 9.8, 10.5, 11.2],
        'Free Cash Flow': [5.3, 6.4, 6.3, 6.4, 6.7],
        'Dividends Paid': [1.8, 2.1, 2.2, 2.4, 2.6]
    }
    
    cf_df = pd.DataFrame(cf_data)
    
    fig_cf = px.line(
        cf_df,
        x='Year',
        y=['Operating CF', 'Free Cash Flow', 'Dividends Paid'],
        title='Cash Flow Trends (T IDR)',
        markers=True
    )
    fig_cf.update_layout(height=400)
    st.plotly_chart(fig_cf, use_container_width=True)

def create_valuation_analysis():
    """Generate valuation analysis"""
    
    st.header("💎 Valuation Analysis")
    
    # Multiple approaches
    st.subheader("📊 Valuation Summary")
    
    # Valuation methods
    valuation_methods = {
        'Method': ['P/E Multiple', 'EV/EBITDA', 'P/B Multiple', 'DCF Model', 'Asset-Based'],
        'Target_Price': [32000, 30500, 28000, 33500, 27000],
        'Current_Price': [25000, 25000, 25000, 25000, 25000],
        'Upside': [28.0, 22.0, 12.0, 34.0, 8.0]
    }
    
    val_df = pd.DataFrame(valuation_methods)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Target prices
        fig_target = px.bar(
            val_df,
            x='Method',
            y='Target_Price',
            title='Target Price by Valuation Method (IDR)',
            color='Upside',
            color_continuous_scale='RdYlGn'
        )
        fig_target.add_hline(y=25000, line_dash="dash", annotation_text="Current Price")
        fig_target.update_layout(height=400)
        st.plotly_chart(fig_target, use_container_width=True)
    
    with col2:
        # Upside potential
        fig_upside = px.bar(
            val_df,
            x='Method',
            y='Upside',
            title='Upside Potential (%)',
            color='Upside',
            color_continuous_scale='RdYlGn',
            text='Upside'
        )
        fig_upside.update_traces(texttemplate='%{text:.0f}%', textposition='outside')
        fig_upside.update_layout(height=400)
        st.plotly_chart(fig_upside, use_container_width=True)
    
    # Peer comparison
    st.subheader("🔍 Peer Valuation Comparison")
    
    peer_comparison = {
        'Company': ['UNTR', 'PTBA', 'ADRO', 'ITMG', 'MDKA'],
        'P/E': [11.9, 8.5, 6.2, 5.8, 15.2],
        'P/B': [2.7, 2.1, 1.8, 1.4, 3.1],
        'EV/EBITDA': [8.9, 6.2, 4.8, 4.2, 12.5],
        'Div_Yield': [4.2, 6.1, 8.5, 12.3, 2.8]
    }
    
    peer_df = pd.DataFrame(peer_comparison)
    
    # Radar chart for peer comparison
    metrics = ['P/E', 'P/B', 'EV/EBITDA', 'Div_Yield']
    
    fig_peer = go.Figure()
    
    # Normalize metrics for radar chart (invert some where lower is better)
    for i, row in peer_df.iterrows():
        if row['Company'] == 'UNTR':
            values = [
                15 - row['P/E'],  # Lower P/E is better, so invert
                4 - row['P/B'],   # Lower P/B is better
                15 - row['EV/EBITDA'],  # Lower EV/EBITDA is better
                row['Div_Yield']  # Higher div yield is better
            ]
            values.append(values[0])  # Close the radar
            
            fig_peer.add_trace(go.Scatterpolar(
                r=values,
                theta=metrics + [metrics[0]],
                fill='toself',
                name='UNTR',
                line_color='red',
                fillcolor='rgba(255, 0, 0, 0.1)'
            ))
    
    fig_peer.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 15])),
        title="UNTR Valuation vs Peer Average (Normalized)",
        height=400
    )
    st.plotly_chart(fig_peer, use_container_width=True)
    
    # Sensitivity analysis
    st.subheader("⚡ Valuation Sensitivity Analysis")
    
    # Create sensitivity table
    growth_rates = [5, 7, 9, 11, 13]
    pe_multiples = [8, 10, 12, 14, 16]
    
    sensitivity_matrix = []
    base_eps = 1680
    
    for growth in growth_rates:
        row = []
        for pe in pe_multiples:
            # Project EPS with growth
            future_eps = base_eps * (1 + growth/100) ** 3  # 3 year projection
            target_price = future_eps * pe
            row.append(target_price)
        sensitivity_matrix.append(row)
    
    # Create heatmap
    fig_sens = px.imshow(
        sensitivity_matrix,
        x=[f"{pe}x" for pe in pe_multiples],
        y=[f"{g}%" for g in growth_rates],
        color_continuous_scale='RdYlGn',
        title='Price Sensitivity: EPS Growth vs P/E Multiple (IDR)',
        aspect='auto'
    )
    
    fig_sens.update_layout(
        xaxis_title='P/E Multiple',
        yaxis_title='EPS Growth Rate',
        height=400
    )
    st.plotly_chart(fig_sens, use_container_width=True)

def create_risk_assessment():
    """Generate risk assessment section"""
    
    st.header("⚠️ Risk Assessment")
    
    # Risk matrix
    risks = {
        'Risk Factor': [
            'Commodity Price Volatility',
            'Cyclical Business Model', 
            'Competition from China',
            'Environmental Regulations',
            'Currency Fluctuation',
            'Economic Slowdown',
            'Supply Chain Disruption',
            'Technological Disruption'
        ],
        'Probability': [80, 70, 60, 40, 65, 45, 30, 35],
        'Impact': [85, 75, 55, 70, 40, 80, 60, 65],
        'Mitigation': [
            'Diversified business model across segments',
            'Counter-cyclical mining contracting business',
            'Strong brand partnerships with global OEMs',
            'Proactive environmental compliance programs',
            'Natural hedge through revenue diversification', 
            'Government infrastructure spending support',
            'Multiple supplier relationships and inventory',
            'Investment in digital transformation'
        ]
    }
    
    risk_df = pd.DataFrame(risks)
    
    # Risk severity score
    risk_df['Risk_Score'] = risk_df['Probability'] * risk_df['Impact'] / 100
    
    # Risk bubble chart
    fig_risk = px.scatter(
        risk_df,
        x='Probability',
        y='Impact', 
        size='Risk_Score',
        color='Risk_Score',
        hover_name='Risk Factor',
        title='Risk Assessment Matrix',
        labels={'Probability': 'Probability (%)', 'Impact': 'Impact (%)'},
        color_continuous_scale='Reds',
        size_max=30
    )
    
    # Add quadrant lines
    fig_risk.add_hline(y=50, line_dash="dash", line_color="gray")
    fig_risk.add_vline(x=50, line_dash="dash", line_color="gray")
    
    # Add quadrant labels
    fig_risk.add_annotation(x=75, y=75, text="High Risk", showarrow=False, 
                           bgcolor="rgba(255,0,0,0.1)", bordercolor="red")
    fig_risk.add_annotation(x=25, y=25, text="Low Risk", showarrow=False,
                           bgcolor="rgba(0,255,0,0.1)", bordercolor="green")
    
    fig_risk.update_layout(height=500)
    st.plotly_chart(fig_risk, use_container_width=True)
    
    # Risk mitigation table
    st.subheader("🛡️ Risk Mitigation Strategies")
    
    # Display top risks with mitigation
    top_risks = risk_df.nlargest(4, 'Risk_Score')[['Risk Factor', 'Risk_Score', 'Mitigation']]
    
    for _, risk in top_risks.iterrows():
        with st.expander(f"🔴 {risk['Risk Factor']} (Score: {risk['Risk_Score']:.0f})"):
            st.write(f"**Mitigation Strategy:** {risk['Mitigation']}")

def create_recommendation():
    """Generate investment recommendation"""
    
    st.header("🎯 Investment Recommendation")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            "Overall Rating",
            "BUY",
            "Strong recommendation"
        )
    
    with col2:
        st.metric(
            "Target Price",
            "IDR 32,000",
            "+28% upside"
        )
    
    with col3:
        st.metric(
            "Time Horizon",
            "12-18 months",
            "Medium term"
        )
    
    # Recommendation rationale
    st.subheader("📋 Investment Rationale")
    
    rationale_tabs = st.tabs(["Bullish Factors", "Risk Considerations", "Catalysts"])
    
    with rationale_tabs[0]:
        st.write("**Key Positive Drivers:**")
        bullish_points = [
            "Market leadership position in growing Indonesian heavy equipment market",
            "Diversified business model providing revenue stability across cycles", 
            "Strong balance sheet with conservative leverage and consistent cash generation",
            "Beneficiary of Indonesia's continued infrastructure development spending",
            "Attractive valuation relative to growth prospects and peer group",
            "Consistent dividend payment history with sustainable payout ratio"
        ]
        
        for point in bullish_points:
            st.write(f"✅ {point}")
    
    with rationale_tabs[1]:
        st.write("**Key Risk Considerations:**")
        risk_points = [
            "Cyclical nature of mining and construction end markets",
            "Exposure to commodity price volatility through mining operations",
            "Competition from lower-cost Chinese heavy equipment manufacturers",
            "Environmental regulations potentially impacting coal mining segment",
            "Dependence on Indonesian economic growth and government spending"
        ]
        
        for point in risk_points:
            st.write(f"⚠️ {point}")
    
    with rationale_tabs[2]:
        st.write("**Potential Catalysts:**")
        catalyst_points = [
            "Acceleration of Indonesian infrastructure spending programs",
            "Recovery in global commodity prices supporting mining segment",
            "New equipment replacement cycle driving heavy equipment sales",
            "Potential acquisition opportunities in fragmented market",
            "Digital transformation creating new service revenue opportunities"
        ]
        
        for point in catalyst_points:
            st.write(f"🚀 {point}")
    
    # Price targets and scenarios
    st.subheader("🎯 Price Targets & Scenarios")
    
    scenarios = {
        'Scenario': ['Bear Case', 'Base Case', 'Bull Case'],
        'Target_Price': [22000, 32000, 40000],
        'Probability': [20, 60, 20],
        'Key_Assumptions': [
            'Economic slowdown, commodity price decline',
            'Steady growth, stable margins, P/E expansion',
            'Strong infrastructure boom, margin expansion'
        ]
    }
    
    scenario_df = pd.DataFrame(scenarios)
    
    fig_scenarios = px.bar(
        scenario_df,
        x='Scenario',
        y='Target_Price',
        color='Probability',
        title='Price Target Scenarios (IDR)',
        color_continuous_scale='RdYlGn',
        text='Target_Price'
    )
    fig_scenarios.update_traces(texttemplate='IDR %{text:,}', textposition='outside')
    fig_scenarios.add_hline(y=25000, line_dash="dash", annotation_text="Current Price")
    fig_scenarios.update_layout(height=400)
    st.plotly_chart(fig_scenarios, use_container_width=True)

def generate_memo_document():
    """Generate downloadable memo document"""
    
    st.header("📄 Generate Investment Memo Document")
    
    # Memo customization options
    col1, col2 = st.columns(2)
    
    with col1:
        memo_type = st.selectbox(
            "Select memo type:",
            list(memo.memo_templates.keys())
        )
        
        include_charts = st.checkbox("Include charts and visualizations", value=True)
        include_risks = st.checkbox("Include detailed risk analysis", value=True)
        
    with col2:
        target_audience = st.selectbox(
            "Target audience:",
            ["Investment Committee", "Portfolio Managers", "Institutional Clients", "Retail Investors"]
        )
        
        format_type = st.selectbox(
            "Output format:",
            ["PDF Report", "PowerPoint Slides", "Word Document", "HTML Summary"]
        )
    
    # Generate button
    if st.button("🔄 Generate Investment Memo", type="primary"):
        
        # Create memo content based on selections
        memo_content = f"""
# INVESTMENT MEMO: PT UNITED TRACTORS TBK (UNTR.JK)

**Date:** {datetime.now().strftime("%B %d, %Y")}
**Analyst:** Investment Research Team
**Target Audience:** {target_audience}
**Recommendation:** BUY

## EXECUTIVE SUMMARY

PT United Tractors Tbk is Indonesia's leading heavy equipment distributor and mining contractor. 
The company operates across three main business segments: heavy equipment distribution (50% of revenue), 
mining contracting services (38%), and coal mining operations (12%).

**Investment Highlights:**
• Market leadership in Indonesian heavy equipment with 40%+ market share
• Diversified business model providing revenue stability across economic cycles
• Strong financial position with conservative leverage (D/E: 0.43x) and consistent cash generation
• Attractive valuation at 11.9x P/E with 28% upside potential to IDR 32,000 target price
• Sustainable dividend yield of 4.2% with consistent payment history

## FINANCIAL PERFORMANCE

**Key Metrics (2024):**
• Revenue: IDR 50.0T (+8.5% YoY)
• Net Income: IDR 8.0T (+2.6% YoY)  
• ROE: 22.9%
• Free Cash Flow: IDR 6.7T
• Dividend per Share: IDR 425

The company demonstrates strong profitability with net margins of 16.0%, above-average returns on equity 
at 22.9%, and consistent free cash flow generation supporting dividend payments and growth investments.

## BUSINESS ANALYSIS

**Competitive Advantages:**
1. **Market Leadership:** Dominant position in Indonesian heavy equipment market
2. **Brand Partnerships:** Exclusive relationships with global OEMs (Komatsu, UD Trucks)
3. **Service Network:** Extensive nationwide service and parts network
4. **Integrated Operations:** Mining contracting provides stable cash flows
5. **Government Relations:** Strong track record with infrastructure projects

**Growth Drivers:**
• Indonesia's continued infrastructure development (National Strategic Projects)
• Equipment replacement cycle in mining and construction sectors
• Digital transformation opportunities in mining operations
• Potential market consolidation and acquisition opportunities

## VALUATION ANALYSIS

**Multiple Valuation Approaches:**
• P/E Multiple: IDR 32,000 (11.9x forward P/E)
• EV/EBITDA: IDR 30,500 (8.9x EV/EBITDA)
• DCF Model: IDR 33,500 (10.5% WACC, 3% terminal growth)
• **Average Target:** IDR 32,000 (+28% upside from current IDR 25,000)

**Peer Comparison:**
UNTR trades at a premium to pure-play mining peers but at a discount to its diversified business model, 
market leadership position, and stable cash flow profile.

## RISK ASSESSMENT

**Key Risks:**
• **Cyclical Business Model:** Exposure to mining and construction cycles
• **Commodity Price Volatility:** Coal mining segment sensitive to price fluctuations
• **Competition:** Increasing competition from Chinese equipment manufacturers
• **Regulatory Risk:** Environmental regulations affecting coal mining operations

**Risk Mitigation:**
• Diversified revenue streams across business segments
• Strong market positions and customer relationships  
• Conservative financial management and flexible cost structure
• Proactive environmental and regulatory compliance

## INVESTMENT RECOMMENDATION

**Rating: BUY**
**Target Price: IDR 32,000**
**Time Horizon: 12-18 months**
**Expected Total Return: 32% (28% capital appreciation + 4% dividend yield)**

**Investment Rationale:**
UNTR represents an attractive investment opportunity combining market leadership, 
diversified business model, strong financial position, and reasonable valuation. 
The company is well-positioned to benefit from Indonesia's continued economic development 
while providing defensive characteristics through its integrated business model.

**Recommended Investment Strategy:**
• Accumulate on any weakness below IDR 26,000
• Target allocation: 2-4% of Indonesia equity exposure
• Monitor commodity price trends and infrastructure spending policies
• Review position if stock reaches IDR 35,000+ or fundamental thesis changes

---
*This investment memo is prepared for informational purposes and does not constitute investment advice. 
Please consult with qualified financial advisors before making investment decisions.*
        """
        
        # Display the generated memo
        st.success("✅ Investment memo generated successfully!")
        
        # Show preview
        with st.expander("📖 Preview Generated Memo"):
            st.markdown(memo_content)
        
        # Download options
        st.download_button(
            label="💾 Download Investment Memo",
            data=memo_content,
            file_name=f"UNTR_Investment_Memo_{datetime.now().strftime('%Y%m%d')}.md",
            mime="text/markdown"
        )

def main():
    """Main application function"""
    
    # Title and navigation
    st.title("📝 UNTR Investment Memo & Pitch Deck Generator")
    st.markdown("### Professional Investment Analysis Documentation")
    st.markdown("---")
    
    # Navigation tabs
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Executive Summary", "Business Analysis", "Financial Analysis", 
        "Valuation", "Risk Assessment", "Generate Memo"
    ])
    
    with tab1:
        create_executive_summary()
    
    with tab2:
        create_business_analysis()
    
    with tab3:
        create_financial_analysis()
    
    with tab4:
        create_valuation_analysis()
    
    with tab5:
        create_risk_assessment()
    
    with tab6:
        create_recommendation()
        generate_memo_document()
    
    # Footer
    st.markdown("---")
    st.markdown("*Professional Investment Research Platform - UNTR Analysis 2025*")

# Initialize memo generator
memo = InvestmentMemoGenerator()

if __name__ == "__main__":
    main()