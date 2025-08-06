# UNTR Financial Analysis - Interactive Dashboards

Professional financial consulting and investment management platform for PT United Tractors Tbk (UNTR.JK) analysis.

## 🚀 Overview

This comprehensive suite provides interactive financial analysis tools matching professional consulting standards. Built for investment professionals, portfolio managers, and financial analysts conducting due diligence and research on Indonesian stocks.

### Key Features

✅ **Due Diligence & Research** - Accelerate analysis from weeks to days  
✅ **Benchmarking** - Compare performance across peer groups  
✅ **Financial Modeling** - Generate sophisticated models with audit trails  
✅ **Investment Memos** - Create professional investment documentation  
✅ **Portfolio Management** - Monitor positions with real-time insights  

## 📊 Available Dashboards

### 1. Benchmarking Dashboard (`interactive_benchmarking.py`)
- **Purpose**: Peer comparison and competitive analysis
- **Features**:
  - Valuation metrics comparison (P/E, P/B, EV/EBITDA)
  - Profitability analysis (ROE, ROA, margins)
  - Financial health scorecards
  - Interactive peer comparison tables
  - Risk-return scatter plots

### 2. Financial Modeling & Analysis (`interactive_financial_modeling.py`)
- **Purpose**: Advanced financial modeling and valuation
- **Features**:
  - Historical financial statements analysis
  - Comprehensive ratio analysis
  - DCF and multiple valuation models
  - Sensitivity and scenario analysis
  - Stock price technical analysis
  - Interactive charts and model assumptions

### 3. Investment Memo Generator (`interactive_memo_generator.py`)
- **Purpose**: Professional investment documentation
- **Features**:
  - Executive summary generation
  - Business and competitive analysis
  - Comprehensive valuation analysis
  - Risk assessment matrices
  - Investment recommendations
  - Downloadable memo documents

### 4. Portfolio Management (`interactive_portfolio_management.py`)
- **Purpose**: Real-time portfolio monitoring and analytics
- **Features**:
  - Portfolio performance tracking
  - Holdings analysis and attribution
  - Risk analytics (VaR, correlation analysis)
  - Performance attribution by stock/sector
  - Monitoring alerts and rebalancing recommendations

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Quick Setup
```bash
# Clone or download the project files
# Navigate to the project directory
cd CFI/Test_py

# Install required packages
pip install -r requirements.txt

# Launch the dashboard launcher
python run_dashboards.py
```

### Manual Package Installation
```bash
pip install streamlit plotly pandas numpy matplotlib seaborn yfinance dash dash-bootstrap-components altair bokeh
```

## 🚀 Usage

### Method 1: Dashboard Launcher (Recommended)
```bash
python run_dashboards.py
```
This provides an interactive menu to launch individual dashboards or run all simultaneously.

### Method 2: Individual Dashboard Launch
```bash
# Benchmarking Dashboard
streamlit run interactive_benchmarking.py --server.port 8501

# Financial Modeling
streamlit run interactive_financial_modeling.py --server.port 8502

# Investment Memo Generator  
streamlit run interactive_memo_generator.py --server.port 8503

# Portfolio Management
streamlit run interactive_portfolio_management.py --server.port 8504
```

### Method 3: Run All Dashboards Simultaneously
The launcher can start all dashboards on different ports for concurrent access.

## 📈 Data Sources & Coverage

### UNTR Analysis Coverage
- **Company**: PT United Tractors Tbk (UNTR.JK)
- **Sector**: Mining & Heavy Equipment
- **Analysis Period**: 2020-2024 (5 years)
- **Peer Group**: PTBA, ADRO, ITMG, MDKA

### Data Points Analyzed
- Financial statements (Income, Balance Sheet, Cash Flow)
- 50+ financial ratios and metrics
- Stock price and technical indicators
- Valuation multiples and DCF analysis
- Risk metrics and correlation analysis
- Sector and peer comparison data

## 💼 Professional Use Cases

### Investment Professionals
- **Due Diligence**: Comprehensive company analysis
- **Valuation**: Multiple approaches with sensitivity analysis
- **Risk Assessment**: Detailed risk matrices and scenarios
- **Peer Comparison**: Industry benchmarking and positioning

### Portfolio Managers
- **Performance Monitoring**: Real-time tracking and attribution
- **Risk Management**: VaR, correlation, and exposure analysis
- **Rebalancing**: Systematic recommendations and alerts
- **Reporting**: Professional client presentations

### Financial Analysts
- **Research Reports**: Investment memo generation
- **Model Building**: Advanced financial modeling tools
- **Scenario Analysis**: Multiple outcome modeling
- **Documentation**: Audit trail and methodology tracking

## 🎯 Key Analysis Features

### Valuation Analysis
- **Multiple Approaches**: P/E, P/B, EV/EBITDA, DCF, Asset-based
- **Sensitivity Analysis**: Growth rate and multiple scenarios
- **Peer Comparison**: Relative valuation positioning
- **Target Price**: Consensus and probability-weighted targets

### Risk Assessment
- **Value at Risk (VaR)**: 95% and 99% confidence levels
- **Stress Testing**: Multiple scenario outcomes
- **Correlation Analysis**: Portfolio diversification metrics
- **Drawdown Analysis**: Maximum loss periods

### Performance Attribution
- **Stock Contribution**: Individual position impact
- **Sector Attribution**: Industry allocation effects
- **Alpha Generation**: Risk-adjusted outperformance
- **Tracking Error**: Active management metrics

## 🔧 Technical Architecture

### Frontend
- **Streamlit**: Interactive web application framework
- **Plotly**: Professional-grade interactive visualizations
- **Bootstrap**: Responsive design components

### Data Processing
- **Pandas**: Financial data manipulation and analysis
- **NumPy**: Numerical computing and statistics
- **yFinance**: Real-time financial data integration

### Visualization Libraries
- **Plotly Express**: Quick statistical charts
- **Plotly Graph Objects**: Custom interactive charts
- **Matplotlib/Seaborn**: Statistical visualization support

## 📁 File Structure

```
CFI/Test_py/
├── README.md                           # This documentation
├── requirements.txt                    # Package dependencies
├── run_dashboards.py                   # Dashboard launcher
├── interactive_benchmarking.py         # Peer comparison dashboard
├── interactive_financial_modeling.py   # Financial modeling dashboard
├── interactive_memo_generator.py       # Investment memo generator
├── interactive_portfolio_management.py # Portfolio analytics dashboard
├── untr_quick_analysis.py             # Quick analysis script
├── untr_due_diligence.py              # Comprehensive analysis
└── untr_analysis_summary.json         # Analysis data export
```

## 🌐 Dashboard Access URLs

When running dashboards, access them via:
- **Benchmarking**: http://localhost:8501
- **Financial Modeling**: http://localhost:8502  
- **Investment Memo**: http://localhost:8503
- **Portfolio Management**: http://localhost:8504

## 🔍 Dashboard Navigation Guide

### Benchmarking Dashboard
1. **Overview**: Market positioning and key metrics
2. **Valuation Metrics**: P/E, P/B, EV/EBITDA comparisons
3. **Profitability Analysis**: Margin and return comparisons
4. **Financial Health**: Balance sheet strength assessment
5. **Detailed Comparison**: Comprehensive peer analysis

### Financial Modeling Dashboard  
1. **Financial Statements**: Income, balance sheet, cash flow analysis
2. **Ratio Analysis**: 50+ financial ratios trending
3. **Valuation Model**: DCF and multiple valuation approaches
4. **Stock Analysis**: Technical analysis and price modeling
5. **Model Summary**: Key insights and recommendations

### Investment Memo Generator
1. **Executive Summary**: Key highlights and thesis
2. **Business Analysis**: Competitive positioning and opportunities
3. **Financial Analysis**: Performance and health metrics
4. **Valuation**: Multiple approaches and target pricing
5. **Risk Assessment**: Risk matrices and mitigation strategies
6. **Generate Memo**: Downloadable professional documentation

### Portfolio Management Dashboard
1. **Portfolio Overview**: Performance and allocation summary
2. **Holdings Analysis**: Individual stock performance and metrics
3. **Risk Analytics**: VaR, correlation, and risk decomposition  
4. **Performance Attribution**: Stock and sector contribution analysis
5. **Monitoring & Alerts**: Position sizing and rebalancing recommendations

## 🎨 Customization Options

### Dashboard Themes
- Professional color schemes
- Corporate branding options
- Responsive layouts for all screen sizes

### Analysis Parameters
- Adjustable time periods
- Customizable peer groups
- Flexible valuation assumptions
- Risk tolerance settings

### Export Capabilities
- PDF report generation
- CSV data exports  
- PowerPoint slide generation
- Interactive chart downloads

## ⚠️ Important Notes

### Data Disclaimer
- Sample data used for demonstration purposes
- Real-time data integration available via API connections
- Historical performance does not guarantee future results
- Professional investment advice should be sought for actual investments

### Performance Optimization
- Dashboards optimized for modern browsers (Chrome, Firefox, Safari)
- Recommended minimum 8GB RAM for optimal performance
- Multiple dashboards can run simultaneously on different ports

## 🐛 Troubleshooting

### Common Issues

**Dashboard won't start**
```bash
# Check if port is already in use
netstat -an | grep :8501

# Use different port
streamlit run interactive_benchmarking.py --server.port 8510
```

**Missing packages error**
```bash
# Reinstall requirements
pip install -r requirements.txt --force-reinstall
```

**Slow performance**
- Close unused browser tabs
- Restart the dashboard
- Clear browser cache

## 📞 Support & Development

### Getting Help
- Check this README for common solutions
- Review error messages in terminal/command prompt
- Ensure all requirements are properly installed

### Feature Requests
- Professional features can be extended for specific use cases
- Custom analysis modules available
- Integration with proprietary data sources supported

## 📄 License & Usage

This financial analysis platform is designed for professional use in:
- Investment research and due diligence
- Portfolio management and monitoring 
- Academic research and education

## To run the Streamlit dashboard locally,here are the step-by-step instructions:

  1. Install Streamlit (if not already
  installed):
  pip install streamlit

  2. Navigate to your project directory:
  cd /Users/yudhajatmiko/CFI/Test_py

  3. Run the Streamlit app:
  streamlit run interactive_benchmarking.py

  4. Access the dashboard:
  - Streamlit will automatically open your
  browser
  - If it doesn't, go to:
  http://localhost:8501

  5. If you get the plotly error, install it
  first:
  pip install plotly
  streamlit run interactive_benchmarking.py
