#%%
import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

def fetch_untr_data(period="10y"):
    """
    Fetch UNTR (United Tractors Tbk) stock data from Yahoo Finance
    UNTR is listed on Indonesia Stock Exchange (IDX) with symbol UNTR.JK
    """
    print("Fetching UNTR stock data...")
    
    # UNTR symbol on Yahoo Finance for Indonesian stocks
    symbol = "UNTR.JK"
    
    try:
        # Create yfinance ticker object
        ticker = yf.Ticker(symbol)
        
        # Get historical data for the last 10 years
        data = ticker.history(period=period)
        
        if data.empty:
            print("No data found for UNTR.JK")
            return None
            
        # Add some basic technical indicators
        data['Returns'] = data['Close'].pct_change()
        data['MA_20'] = data['Close'].rolling(window=20).mean()
        data['MA_50'] = data['Close'].rolling(window=50).mean()
        data['Volatility'] = data['Returns'].rolling(window=20).std()
        
        # Get company info
        info = ticker.info
        
        print(f"Company: {info.get('longName', 'United Tractors Tbk')}")
        print(f"Sector: {info.get('sector', 'N/A')}")
        print(f"Industry: {info.get('industry', 'N/A')}")
        print(f"Data period: {data.index[0].strftime('%Y-%m-%d')} to {data.index[-1].strftime('%Y-%m-%d')}")
        print(f"Total records: {len(data)}")
        
        return data, info
        
    except Exception as e:
        print(f"Error fetching data: {str(e)}")
        return None, None

def analyze_untr_data(data):
    """Basic analysis of UNTR stock data"""
    if data is None:
        return
    
    print("\n=== UNTR Stock Analysis ===")
    print(f"Period: {data.index[0].strftime('%Y-%m-%d')} to {data.index[-1].strftime('%Y-%m-%d')}")
    
    # Basic statistics
    print(f"\nPrice Statistics (IDR):")
    print(f"Current Price: {data['Close'].iloc[-1]:,.2f}")
    print(f"Highest Price: {data['High'].max():,.2f}")
    print(f"Lowest Price: {data['Low'].min():,.2f}")
    print(f"Average Price: {data['Close'].mean():,.2f}")
    
    # Returns analysis
    print(f"\nReturns Analysis:")
    print(f"Total Return: {((data['Close'].iloc[-1] / data['Close'].iloc[0]) - 1) * 100:.2f}%")
    print(f"Annualized Return: {(((data['Close'].iloc[-1] / data['Close'].iloc[0]) ** (252/len(data))) - 1) * 100:.2f}%")
    print(f"Average Daily Return: {data['Returns'].mean() * 100:.3f}%")
    print(f"Daily Volatility: {data['Returns'].std() * 100:.3f}%")
    print(f"Annualized Volatility: {data['Returns'].std() * np.sqrt(252) * 100:.2f}%")
    
    # Trading volume
    print(f"\nTrading Volume:")
    print(f"Average Daily Volume: {data['Volume'].mean():,.0f}")
    print(f"Highest Volume: {data['Volume'].max():,.0f}")

def plot_untr_data(data, save_plots=True):
    """Create visualizations for UNTR stock data"""
    if data is None:
        return
    
    # Set style
    plt.style.use('seaborn-v0_8')
    
    # Create subplots
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle('UNTR (United Tractors Tbk) - Stock Analysis', fontsize=16, fontweight='bold')
    
    # 1. Price chart with moving averages
    axes[0, 0].plot(data.index, data['Close'], label='Close Price', linewidth=1)
    axes[0, 0].plot(data.index, data['MA_20'], label='MA 20', alpha=0.7)
    axes[0, 0].plot(data.index, data['MA_50'], label='MA 50', alpha=0.7)
    axes[0, 0].set_title('Stock Price with Moving Averages')
    axes[0, 0].set_ylabel('Price (IDR)')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)
    
    # 2. Volume
    axes[0, 1].bar(data.index, data['Volume'], alpha=0.6, width=1)
    axes[0, 1].set_title('Trading Volume')
    axes[0, 1].set_ylabel('Volume')
    axes[0, 1].grid(True, alpha=0.3)
    
    # 3. Daily returns histogram
    axes[1, 0].hist(data['Returns'].dropna() * 100, bins=50, alpha=0.7, edgecolor='black')
    axes[1, 0].set_title('Daily Returns Distribution')
    axes[1, 0].set_xlabel('Daily Returns (%)')
    axes[1, 0].set_ylabel('Frequency')
    axes[1, 0].grid(True, alpha=0.3)
    
    # 4. Volatility over time
    axes[1, 1].plot(data.index, data['Volatility'] * 100, color='red', alpha=0.7)
    axes[1, 1].set_title('20-Day Rolling Volatility')
    axes[1, 1].set_ylabel('Volatility (%)')
    axes[1, 1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    if save_plots:
        plt.savefig('untr_analysis.png', dpi=300, bbox_inches='tight')
        print("\nPlot saved as 'untr_analysis.png'")
    
    plt.show()

def save_data_to_csv(data, filename='untr_stock_data.csv'):
    """Save the stock data to CSV file"""
    if data is None:
        return
    
    data.to_csv(filename)
    print(f"\nData saved to '{filename}'")
    print(f"Columns: {list(data.columns)}")

if __name__ == "__main__":
    print("UNTR Stock Data Fetcher - Indonesian Stock Exchange")
    print("="*50)
    
    # Fetch data
    stock_data, company_info = fetch_untr_data()
    
    if stock_data is not None:
        # Analyze data
        analyze_untr_data(stock_data)
        
        # Create visualizations
        plot_untr_data(stock_data)
        
        # Save to CSV
        save_data_to_csv(stock_data)
        
        print("\n=== Data Summary ===")
        print(stock_data.head())
        print("\n" + "="*50)
        print("Analysis complete!")
    else:
        print("Failed to fetch UNTR data. Please check your internet connection.")
# %%
