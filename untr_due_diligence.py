import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
import json
from typing import Dict, List, Optional, Tuple
warnings.filterwarnings('ignore')

class UNTRDueDiligence:
    """
    Comprehensive due diligence and financial analysis for UNTR (United Tractors Tbk)
    """
    
    def __init__(self):
        self.symbol = "UNTR.JK"
        self.ticker = None
        self.stock_data = None
        self.financial_data = {}
        self.peer_symbols = ["MDKA.JK", "PTBA.JK", "ADRO.JK", "ITMG.JK"]  # Indonesian mining peers
        self.peer_data = {}
        
    def initialize_ticker(self):
        """Initialize yfinance ticker with error handling"""
        try:
            self.ticker = yf.Ticker(self.symbol)
            return True
        except Exception as e:
            print(f"Error initializing ticker: {e}")
            return False
    
    def fetch_stock_data(self, period="5y") -> Optional[pd.DataFrame]:
        """Fetch historical stock price data"""
        print(f"Fetching {period} stock data for UNTR...")
        
        if not self.initialize_ticker():
            return None
            
        try:
            data = self.ticker.history(period=period)
            if data.empty:
                print("No stock data available")
                return None
                
            # Add technical indicators
            data['Returns'] = data['Close'].pct_change()
            data['Volatility_20D'] = data['Returns'].rolling(20).std() * np.sqrt(252)
            data['MA_20'] = data['Close'].rolling(20).mean()
            data['MA_50'] = data['Close'].rolling(50).mean()
            data['MA_200'] = data['Close'].rolling(200).mean()
            data['RSI'] = self.calculate_rsi(data['Close'])
            
            self.stock_data = data
            print(f"✓ Stock data fetched: {len(data)} records from {data.index[0].date()} to {data.index[-1].date()}")
            return data
            
        except Exception as e:
            print(f"Error fetching stock data: {e}")
            return None
    
    def calculate_rsi(self, prices, window=14):
        """Calculate Relative Strength Index"""
        delta = prices.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        return rsi
    
    def fetch_financial_statements(self) -> Dict:
        """Fetch comprehensive financial statements"""
        print("Fetching financial statements...")
        
        if not self.ticker:
            if not self.initialize_ticker():
                return {}
        
        try:
            # Get financial statements
            financials = {
                'income_statement': self.ticker.financials,
                'balance_sheet': self.ticker.balance_sheet,
                'cash_flow': self.ticker.cashflow,
                'quarterly_financials': self.ticker.quarterly_financials,
                'quarterly_balance_sheet': self.ticker.quarterly_balance_sheet,
                'quarterly_cashflow': self.ticker.quarterly_cashflow
            }
            
            # Get company info and key metrics
            info = self.ticker.info
            
            self.financial_data = {
                'statements': financials,
                'info': info,
                'key_metrics': self.extract_key_metrics(financials, info)
            }
            
            print("✓ Financial statements fetched successfully")
            return self.financial_data
            
        except Exception as e:
            print(f"Error fetching financial data: {e}")
            return {}
    
    def extract_key_metrics(self, financials: Dict, info: Dict) -> Dict:
        """Extract key financial metrics and ratios"""
        metrics = {}
        
        try:
            # Basic company info
            metrics['company_info'] = {
                'name': info.get('longName', 'United Tractors Tbk'),
                'sector': info.get('sector', 'Mining'),
                'industry': info.get('industry', 'Heavy Machinery'),
                'market_cap': info.get('marketCap', 0),
                'enterprise_value': info.get('enterpriseValue', 0),
                'employees': info.get('fullTimeEmployees', 0)
            }
            
            # Valuation metrics
            metrics['valuation'] = {
                'pe_ratio': info.get('forwardPE', info.get('trailingPE', 0)),
                'pb_ratio': info.get('priceToBook', 0),
                'ps_ratio': info.get('priceToSalesTrailing12Months', 0),
                'peg_ratio': info.get('pegRatio', 0),
                'ev_revenue': info.get('enterpriseToRevenue', 0),
                'ev_ebitda': info.get('enterpriseToEbitda', 0)
            }
            
            # Profitability metrics
            metrics['profitability'] = {
                'profit_margin': info.get('profitMargins', 0),
                'operating_margin': info.get('operatingMargins', 0),
                'gross_margin': info.get('grossMargins', 0),
                'roe': info.get('returnOnEquity', 0),
                'roa': info.get('returnOnAssets', 0),
                'roic': info.get('returnOnCapital', 0)
            }
            
            # Financial health
            metrics['financial_health'] = {
                'debt_to_equity': info.get('debtToEquity', 0),
                'current_ratio': info.get('currentRatio', 0),
                'quick_ratio': info.get('quickRatio', 0),
                'total_cash': info.get('totalCash', 0),
                'total_debt': info.get('totalDebt', 0),
                'free_cash_flow': info.get('freeCashflow', 0)
            }
            
            # Growth metrics
            metrics['growth'] = {
                'revenue_growth': info.get('revenueGrowth', 0),
                'earnings_growth': info.get('earningsGrowth', 0),
                'revenue_per_share': info.get('revenuePerShare', 0),
                'book_value': info.get('bookValue', 0)
            }
            
            # Dividend information
            metrics['dividends'] = {
                'dividend_yield': info.get('dividendYield', 0),
                'payout_ratio': info.get('payoutRatio', 0),
                'dividend_rate': info.get('dividendRate', 0),
                'ex_dividend_date': info.get('exDividendDate', None)
            }
            
            return metrics
            
        except Exception as e:
            print(f"Error extracting metrics: {e}")
            return {}
    
    def fetch_peer_comparison(self) -> Dict:
        """Fetch data for peer companies comparison"""
        print("Fetching peer company data for benchmarking...")
        
        peer_data = {}
        
        for symbol in self.peer_symbols:
            try:
                print(f"  Fetching {symbol}...")
                peer_ticker = yf.Ticker(symbol)
                peer_info = peer_ticker.info
                
                peer_data[symbol] = {
                    'name': peer_info.get('longName', symbol),
                    'market_cap': peer_info.get('marketCap', 0),
                    'pe_ratio': peer_info.get('forwardPE', peer_info.get('trailingPE', 0)),
                    'pb_ratio': peer_info.get('priceToBook', 0),
                    'ps_ratio': peer_info.get('priceToSalesTrailing12Months', 0),
                    'profit_margin': peer_info.get('profitMargins', 0),
                    'roe': peer_info.get('returnOnEquity', 0),
                    'debt_to_equity': peer_info.get('debtToEquity', 0),
                    'dividend_yield': peer_info.get('dividendYield', 0),
                    'revenue_growth': peer_info.get('revenueGrowth', 0)
                }
                
            except Exception as e:
                print(f"  Error fetching {symbol}: {e}")
                continue
        
        self.peer_data = peer_data
        print(f"✓ Peer data fetched for {len(peer_data)} companies")
        return peer_data
    
    def generate_peer_comparison_table(self) -> pd.DataFrame:
        """Generate peer comparison table"""
        if not self.peer_data or not self.financial_data:
            print("Missing peer or financial data for comparison")
            return pd.DataFrame()
        
        # Add UNTR data to comparison
        untr_metrics = self.financial_data.get('key_metrics', {})
        comparison_data = {'UNTR.JK': {
            'name': untr_metrics.get('company_info', {}).get('name', 'United Tractors Tbk'),
            'market_cap': untr_metrics.get('company_info', {}).get('market_cap', 0),
            'pe_ratio': untr_metrics.get('valuation', {}).get('pe_ratio', 0),
            'pb_ratio': untr_metrics.get('valuation', {}).get('pb_ratio', 0),
            'ps_ratio': untr_metrics.get('valuation', {}).get('ps_ratio', 0),
            'profit_margin': untr_metrics.get('profitability', {}).get('profit_margin', 0),
            'roe': untr_metrics.get('profitability', {}).get('roe', 0),
            'debt_to_equity': untr_metrics.get('financial_health', {}).get('debt_to_equity', 0),
            'dividend_yield': untr_metrics.get('dividends', {}).get('dividend_yield', 0),
            'revenue_growth': untr_metrics.get('growth', {}).get('revenue_growth', 0)
        }}
        
        # Add peer data
        comparison_data.update(self.peer_data)
        
        # Create DataFrame
        df = pd.DataFrame.from_dict(comparison_data, orient='index')
        
        # Convert percentages and format
        percentage_cols = ['profit_margin', 'roe', 'dividend_yield', 'revenue_growth']
        for col in percentage_cols:
            if col in df.columns:
                df[col] = df[col] * 100  # Convert to percentage
        
        return df
    
    def create_comprehensive_analysis(self):
        """Create comprehensive financial analysis visualizations"""
        if self.stock_data is None or not self.financial_data:
            print("Missing required data for analysis")
            return
        
        # Set style
        plt.style.use('seaborn-v0_8')
        
        # Create comprehensive dashboard
        fig = plt.figure(figsize=(20, 15))
        
        # 1. Stock Price Performance
        ax1 = plt.subplot(3, 4, 1)
        self.stock_data['Close'].plot(ax=ax1, color='blue', linewidth=1)
        self.stock_data['MA_20'].plot(ax=ax1, color='red', alpha=0.7, linewidth=1)
        self.stock_data['MA_50'].plot(ax=ax1, color='green', alpha=0.7, linewidth=1)
        ax1.set_title('Stock Price & Moving Averages', fontweight='bold')
        ax1.legend(['Close', 'MA20', 'MA50'])
        ax1.grid(True, alpha=0.3)
        
        # 2. Volume Analysis
        ax2 = plt.subplot(3, 4, 2)
        self.stock_data['Volume'].plot(kind='bar', ax=ax2, alpha=0.6, color='orange')
        ax2.set_title('Trading Volume', fontweight='bold')
        ax2.grid(True, alpha=0.3)
        
        # 3. Returns Distribution
        ax3 = plt.subplot(3, 4, 3)
        returns = self.stock_data['Returns'].dropna() * 100
        ax3.hist(returns, bins=50, alpha=0.7, color='purple', edgecolor='black')
        ax3.axvline(returns.mean(), color='red', linestyle='--', label=f'Mean: {returns.mean():.2f}%')
        ax3.set_title('Daily Returns Distribution', fontweight='bold')
        ax3.set_xlabel('Returns (%)')
        ax3.legend()
        ax3.grid(True, alpha=0.3)
        
        # 4. RSI
        ax4 = plt.subplot(3, 4, 4)
        self.stock_data['RSI'].plot(ax=ax4, color='purple')
        ax4.axhline(70, color='red', linestyle='--', alpha=0.7)
        ax4.axhline(30, color='green', linestyle='--', alpha=0.7)
        ax4.set_title('RSI (Relative Strength Index)', fontweight='bold')
        ax4.grid(True, alpha=0.3)
        
        # 5. Peer Comparison - PE Ratios
        if self.peer_data:
            ax5 = plt.subplot(3, 4, 5)
            peer_df = self.generate_peer_comparison_table()
            if not peer_df.empty:
                peer_df['pe_ratio'].plot(kind='bar', ax=ax5, color='skyblue')
                ax5.set_title('P/E Ratio Comparison', fontweight='bold')
                ax5.set_ylabel('P/E Ratio')
                ax5.tick_params(axis='x', rotation=45)
                ax5.grid(True, alpha=0.3)
        
        # 6. Profitability Comparison
        if self.peer_data:
            ax6 = plt.subplot(3, 4, 6)
            if not peer_df.empty:
                peer_df['profit_margin'].plot(kind='bar', ax=ax6, color='lightgreen')
                ax6.set_title('Profit Margin Comparison (%)', fontweight='bold')
                ax6.set_ylabel('Profit Margin (%)')
                ax6.tick_params(axis='x', rotation=45)
                ax6.grid(True, alpha=0.3)
        
        # 7. Market Cap Comparison
        if self.peer_data:
            ax7 = plt.subplot(3, 4, 7)
            if not peer_df.empty:
                market_caps = peer_df['market_cap'] / 1e12  # Convert to trillions
                market_caps.plot(kind='bar', ax=ax7, color='gold')
                ax7.set_title('Market Cap Comparison (T IDR)', fontweight='bold')
                ax7.set_ylabel('Market Cap (Trillions IDR)')
                ax7.tick_params(axis='x', rotation=45)
                ax7.grid(True, alpha=0.3)
        
        # 8. Volatility Analysis
        ax8 = plt.subplot(3, 4, 8)
        self.stock_data['Volatility_20D'].plot(ax=ax8, color='red', alpha=0.8)
        ax8.set_title('20-Day Volatility', fontweight='bold')
        ax8.set_ylabel('Annualized Volatility')
        ax8.grid(True, alpha=0.3)
        
        # 9-12. Financial Metrics Summary (Text boxes)
        metrics = self.financial_data.get('key_metrics', {})
        
        # Financial Health
        ax9 = plt.subplot(3, 4, 9)
        ax9.axis('off')
        health_text = f"""FINANCIAL HEALTH
        
Current Ratio: {metrics.get('financial_health', {}).get('current_ratio', 0):.2f}
Debt/Equity: {metrics.get('financial_health', {}).get('debt_to_equity', 0):.2f}
Free Cash Flow: {metrics.get('financial_health', {}).get('free_cash_flow', 0)/1e9:.1f}B IDR
Total Debt: {metrics.get('financial_health', {}).get('total_debt', 0)/1e9:.1f}B IDR"""
        ax9.text(0.1, 0.5, health_text, fontsize=10, verticalalignment='center',
                bbox=dict(boxstyle="round,pad=0.3", facecolor="lightblue"))
        
        # Profitability
        ax10 = plt.subplot(3, 4, 10)
        ax10.axis('off')
        profit_text = f"""PROFITABILITY
        
Profit Margin: {metrics.get('profitability', {}).get('profit_margin', 0)*100:.1f}%
Operating Margin: {metrics.get('profitability', {}).get('operating_margin', 0)*100:.1f}%
ROE: {metrics.get('profitability', {}).get('roe', 0)*100:.1f}%
ROA: {metrics.get('profitability', {}).get('roa', 0)*100:.1f}%"""
        ax10.text(0.1, 0.5, profit_text, fontsize=10, verticalalignment='center',
                 bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgreen"))
        
        # Valuation
        ax11 = plt.subplot(3, 4, 11)
        ax11.axis('off')
        valuation_text = f"""VALUATION
        
P/E Ratio: {metrics.get('valuation', {}).get('pe_ratio', 0):.1f}
P/B Ratio: {metrics.get('valuation', {}).get('pb_ratio', 0):.1f}
P/S Ratio: {metrics.get('valuation', {}).get('ps_ratio', 0):.1f}
EV/EBITDA: {metrics.get('valuation', {}).get('ev_ebitda', 0):.1f}"""
        ax11.text(0.1, 0.5, valuation_text, fontsize=10, verticalalignment='center',
                 bbox=dict(boxstyle="round,pad=0.3", facecolor="lightyellow"))
        
        # Growth & Dividends
        ax12 = plt.subplot(3, 4, 12)
        ax12.axis('off')
        growth_text = f"""GROWTH & DIVIDENDS
        
Revenue Growth: {metrics.get('growth', {}).get('revenue_growth', 0)*100:.1f}%
Earnings Growth: {metrics.get('growth', {}).get('earnings_growth', 0)*100:.1f}%
Dividend Yield: {metrics.get('dividends', {}).get('dividend_yield', 0)*100:.1f}%
Payout Ratio: {metrics.get('dividends', {}).get('payout_ratio', 0)*100:.1f}%"""
        ax12.text(0.1, 0.5, growth_text, fontsize=10, verticalalignment='center',
                 bbox=dict(boxstyle="round,pad=0.3", facecolor="lightcoral"))
        
        plt.suptitle('UNTR - COMPREHENSIVE DUE DILIGENCE ANALYSIS', fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.savefig('untr_due_diligence_report.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def generate_investment_memo(self) -> str:
        """Generate investment memo with key findings"""
        if not self.financial_data:
            return "Insufficient data for investment memo"
        
        metrics = self.financial_data.get('key_metrics', {})
        
        memo = f"""
INVESTMENT MEMO - UNTR (UNITED TRACTORS TBK)
============================================

EXECUTIVE SUMMARY
-----------------
Company: {metrics.get('company_info', {}).get('name', 'United Tractors Tbk')}
Sector: {metrics.get('company_info', {}).get('sector', 'Mining')}
Industry: {metrics.get('company_info', {}).get('industry', 'Heavy Machinery')}
Market Cap: {metrics.get('company_info', {}).get('market_cap', 0)/1e12:.2f} Trillion IDR

KEY VALUATION METRICS
---------------------
P/E Ratio: {metrics.get('valuation', {}).get('pe_ratio', 0):.2f}
P/B Ratio: {metrics.get('valuation', {}).get('pb_ratio', 0):.2f}
P/S Ratio: {metrics.get('valuation', {}).get('ps_ratio', 0):.2f}
EV/EBITDA: {metrics.get('valuation', {}).get('ev_ebitda', 0):.2f}

FINANCIAL PERFORMANCE
--------------------
Profit Margin: {metrics.get('profitability', {}).get('profit_margin', 0)*100:.1f}%
Operating Margin: {metrics.get('profitability', {}).get('operating_margin', 0)*100:.1f}%
ROE: {metrics.get('profitability', {}).get('roe', 0)*100:.1f}%
ROA: {metrics.get('profitability', {}).get('roa', 0)*100:.1f}%

FINANCIAL HEALTH
---------------
Current Ratio: {metrics.get('financial_health', {}).get('current_ratio', 0):.2f}
Debt-to-Equity: {metrics.get('financial_health', {}).get('debt_to_equity', 0):.2f}
Free Cash Flow: {metrics.get('financial_health', {}).get('free_cash_flow', 0)/1e9:.1f} Billion IDR

GROWTH & RETURNS
---------------
Revenue Growth: {metrics.get('growth', {}).get('revenue_growth', 0)*100:.1f}%
Earnings Growth: {metrics.get('growth', {}).get('earnings_growth', 0)*100:.1f}%
Dividend Yield: {metrics.get('dividends', {}).get('dividend_yield', 0)*100:.1f}%

RISK ASSESSMENT
--------------
"""
        
        # Add basic risk assessment based on metrics
        debt_ratio = metrics.get('financial_health', {}).get('debt_to_equity', 0)
        current_ratio = metrics.get('financial_health', {}).get('current_ratio', 0)
        
        if debt_ratio > 1:
            memo += "• High debt-to-equity ratio indicates elevated financial risk\n"
        if current_ratio < 1:
            memo += "• Current ratio below 1 suggests potential liquidity concerns\n"
        
        memo += f"""
PEER COMPARISON
--------------
"""
        
        if self.peer_data:
            peer_df = self.generate_peer_comparison_table()
            if not peer_df.empty:
                untr_pe = peer_df.loc['UNTR.JK', 'pe_ratio'] if 'UNTR.JK' in peer_df.index else 0
                avg_peer_pe = peer_df[peer_df.index != 'UNTR.JK']['pe_ratio'].mean()
                memo += f"UNTR P/E ({untr_pe:.1f}) vs Peer Average ({avg_peer_pe:.1f})\n"
        
        memo += """
RECOMMENDATION
--------------
[This section would include investment recommendation based on analysis]

"""
        
        return memo
    
    def export_data(self):
        """Export all data to files for further analysis"""
        # Export stock data
        if self.stock_data is not None:
            self.stock_data.to_csv('untr_stock_data_detailed.csv')
            print("✓ Stock data exported to untr_stock_data_detailed.csv")
        
        # Export financial metrics
        if self.financial_data:
            with open('untr_financial_metrics.json', 'w') as f:
                json.dump(self.financial_data['key_metrics'], f, indent=2, default=str)
            print("✓ Financial metrics exported to untr_financial_metrics.json")
        
        # Export peer comparison
        if self.peer_data:
            peer_df = self.generate_peer_comparison_table()
            peer_df.to_csv('untr_peer_comparison.csv')
            print("✓ Peer comparison exported to untr_peer_comparison.csv")
        
        # Export investment memo
        memo = self.generate_investment_memo()
        with open('untr_investment_memo.txt', 'w') as f:
            f.write(memo)
        print("✓ Investment memo exported to untr_investment_memo.txt")

def main():
    """Main execution function"""
    print("UNTR DUE DILIGENCE & FINANCIAL ANALYSIS")
    print("="*50)
    
    # Initialize analysis
    dd = UNTRDueDiligence()
    
    # Fetch all data
    print("\n1. FETCHING STOCK DATA...")
    dd.fetch_stock_data(period="5y")
    
    print("\n2. FETCHING FINANCIAL STATEMENTS...")
    dd.fetch_financial_statements()
    
    print("\n3. FETCHING PEER DATA...")
    dd.fetch_peer_comparison()
    
    # Generate analysis
    print("\n4. CREATING COMPREHENSIVE ANALYSIS...")
    dd.create_comprehensive_analysis()
    
    print("\n5. GENERATING INVESTMENT MEMO...")
    memo = dd.generate_investment_memo()
    print(memo)
    
    print("\n6. EXPORTING DATA...")
    dd.export_data()
    
    print("\n" + "="*50)
    print("✓ DUE DILIGENCE ANALYSIS COMPLETE")
    print("\nFiles generated:")
    print("• untr_due_diligence_report.png - Comprehensive visual analysis")
    print("• untr_stock_data_detailed.csv - Historical stock data")
    print("• untr_financial_metrics.json - Key financial metrics")
    print("• untr_peer_comparison.csv - Peer benchmarking data")
    print("• untr_investment_memo.txt - Investment memo")

if __name__ == "__main__":
    main()