import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

# Set style
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class PNGBenchmarking:
    def __init__(self):
        self.load_data()
        self.output_dir = "benchmark_charts"
        os.makedirs(self.output_dir, exist_ok=True)
        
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
        
        self.df = pd.DataFrame.from_dict(self.companies_data, orient='index')
        self.df.index.name = 'Ticker'
        self.df = self.df.reset_index()

    def create_valuation_charts(self):
        """Create valuation comparison charts"""
        
        # P/E and P/B Ratio comparison
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # P/E Ratio
        colors = ['#FF6B6B' if ticker == 'UNTR' else '#4ECDC4' for ticker in self.df['Ticker']]
        bars1 = ax1.bar(self.df['Ticker'], self.df['pe_ratio'], color=colors)
        ax1.set_title('P/E Ratio Comparison', fontsize=14, fontweight='bold')
        ax1.set_ylabel('P/E Ratio')
        ax1.axhline(y=self.df['pe_ratio'].mean(), color='red', linestyle='--', 
                   label=f'Average: {self.df["pe_ratio"].mean():.1f}')
        ax1.legend()
        
        # Add value labels on bars
        for bar in bars1:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                    f'{height:.1f}', ha='center', va='bottom')
        
        # P/B Ratio
        bars2 = ax2.bar(self.df['Ticker'], self.df['pb_ratio'], color=colors)
        ax2.set_title('P/B Ratio Comparison', fontsize=14, fontweight='bold')
        ax2.set_ylabel('P/B Ratio')
        ax2.axhline(y=self.df['pb_ratio'].mean(), color='red', linestyle='--',
                   label=f'Average: {self.df["pb_ratio"].mean():.1f}')
        ax2.legend()
        
        # Add value labels on bars
        for bar in bars2:
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height + 0.05,
                    f'{height:.1f}', ha='center', va='bottom')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/valuation_ratios.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # EV/EBITDA vs FCF Yield Scatter
        fig, ax = plt.subplots(figsize=(10, 8))
        
        scatter = ax.scatter(self.df['ev_ebitda'], self.df['fcf_yield'], 
                           s=self.df['market_cap']*3, alpha=0.7, 
                           c=range(len(self.df)), cmap='viridis')
        
        for i, ticker in enumerate(self.df['Ticker']):
            ax.annotate(ticker, (self.df['ev_ebitda'].iloc[i], self.df['fcf_yield'].iloc[i]),
                       xytext=(5, 5), textcoords='offset points', fontweight='bold')
        
        ax.set_xlabel('EV/EBITDA')
        ax.set_ylabel('FCF Yield (%)')
        ax.set_title('EV/EBITDA vs Free Cash Flow Yield\n(Bubble size = Market Cap)', 
                     fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)
        
        plt.savefig(f'{self.output_dir}/valuation_matrix.png', dpi=300, bbox_inches='tight')
        plt.close()

    def create_profitability_charts(self):
        """Create profitability analysis charts"""
        
        # Profitability metrics comparison
        metrics = ['profit_margin', 'ebitda_margin', 'gross_margin']
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        x = np.arange(len(self.df['Ticker']))
        width = 0.25
        
        for i, metric in enumerate(metrics):
            bars = ax.bar(x + i*width, self.df[metric], width, 
                         label=metric.replace('_', ' ').title())
        
        ax.set_xlabel('Company')
        ax.set_ylabel('Percentage (%)')
        ax.set_title('Margin Comparison', fontsize=14, fontweight='bold')
        ax.set_xticks(x + width)
        ax.set_xticklabels(self.df['Ticker'])
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/profitability_margins.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # ROE vs ROA comparison
        fig, ax = plt.subplots(figsize=(10, 6))
        
        x = np.arange(len(self.df['Ticker']))
        width = 0.35
        
        bars1 = ax.bar(x - width/2, self.df['roe'], width, label='ROE', alpha=0.8)
        bars2 = ax.bar(x + width/2, self.df['roa'], width, label='ROA', alpha=0.8)
        
        ax.set_xlabel('Company')
        ax.set_ylabel('Return (%)')
        ax.set_title('Return on Equity vs Return on Assets', fontsize=14, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(self.df['Ticker'])
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        # Add value labels
        for bars in [bars1, bars2]:
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height + 0.3,
                       f'{height:.1f}%', ha='center', va='bottom', fontsize=9)
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/return_metrics.png', dpi=300, bbox_inches='tight')
        plt.close()

    def create_financial_health_charts(self):
        """Create financial health analysis charts"""
        
        # Debt-to-Equity and Liquidity ratios
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # Debt-to-Equity
        colors = ['red' if de > 0.5 else 'green' for de in self.df['debt_equity']]
        bars1 = ax1.bar(self.df['Ticker'], self.df['debt_equity'], color=colors, alpha=0.7)
        ax1.axhline(y=0.5, color='orange', linestyle='--', 
                   label='Conservative Threshold: 0.5')
        ax1.set_title('Debt-to-Equity Ratio', fontsize=14, fontweight='bold')
        ax1.set_ylabel('D/E Ratio')
        ax1.legend()
        
        # Add value labels
        for bar in bars1:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height + 0.01,
                    f'{height:.2f}', ha='center', va='bottom')
        
        # Liquidity ratios
        x = np.arange(len(self.df['Ticker']))
        width = 0.35
        
        bars2 = ax2.bar(x - width/2, self.df['current_ratio'], width, 
                       label='Current Ratio', alpha=0.8)
        bars3 = ax2.bar(x + width/2, self.df['quick_ratio'], width, 
                       label='Quick Ratio', alpha=0.8)
        
        ax2.axhline(y=1.0, color='red', linestyle='--', 
                   label='Minimum Threshold: 1.0')
        ax2.set_xlabel('Company')
        ax2.set_ylabel('Ratio')
        ax2.set_title('Liquidity Ratios', fontsize=14, fontweight='bold')
        ax2.set_xticks(x)
        ax2.set_xticklabels(self.df['Ticker'])
        ax2.legend()
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/financial_health.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # Financial Health Score
        health_scores = []
        for _, row in self.df.iterrows():
            score = 0
            score += 20 if row['debt_equity'] < 0.5 else 10 if row['debt_equity'] < 1.0 else 0
            score += 20 if row['current_ratio'] > 2.0 else 10 if row['current_ratio'] > 1.5 else 0
            score += 20 if row['roe'] > 20 else 10 if row['roe'] > 15 else 0
            score += 20 if row['fcf_yield'] > 8 else 10 if row['fcf_yield'] > 5 else 0
            score += 20 if row['pe_ratio'] < 8 else 10 if row['pe_ratio'] < 12 else 0
            health_scores.append(score)
        
        self.df['health_score'] = health_scores
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        colors = plt.cm.RdYlGn(np.array(health_scores)/100)
        bars = ax.bar(self.df['Ticker'], health_scores, color=colors)
        
        ax.set_title('Overall Financial Health Score (0-100)', fontsize=14, fontweight='bold')
        ax.set_ylabel('Health Score')
        ax.set_xlabel('Company')
        
        # Add value labels
        for bar, score in zip(bars, health_scores):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height + 1,
                    f'{score}', ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/health_scores.png', dpi=300, bbox_inches='tight')
        plt.close()

    def create_overview_chart(self):
        """Create market overview chart"""
        
        fig, ax = plt.subplots(figsize=(12, 8))
        
        scatter = ax.scatter(self.df['market_cap'], self.df['roe'], 
                           s=self.df['pe_ratio']*30, alpha=0.7,
                           c=range(len(self.df)), cmap='tab10')
        
        for i, ticker in enumerate(self.df['Ticker']):
            ax.annotate(ticker, (self.df['market_cap'].iloc[i], self.df['roe'].iloc[i]),
                       xytext=(5, 5), textcoords='offset points', fontweight='bold')
        
        ax.set_xlabel('Market Cap (B IDR)')
        ax.set_ylabel('ROE (%)')
        ax.set_title('Market Cap vs ROE Performance\n(Bubble size = P/E Ratio)', 
                     fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/market_overview.png', dpi=300, bbox_inches='tight')
        plt.close()

    def create_comparison_heatmap(self):
        """Create peer comparison heatmap"""
        
        # Select key metrics for heatmap
        heatmap_metrics = ['pe_ratio', 'pb_ratio', 'roe', 'roa', 'debt_equity', 
                          'profit_margin', 'dividend_yield', 'fcf_yield']
        
        heatmap_data = self.df.set_index('Ticker')[heatmap_metrics]
        
        # Normalize data for better visualization (z-score)
        heatmap_data_norm = (heatmap_data - heatmap_data.mean()) / heatmap_data.std()
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        sns.heatmap(heatmap_data_norm.T, annot=True, fmt='.1f', cmap='RdYlGn_r',
                   center=0, ax=ax, cbar_kws={'label': 'Standard Deviations from Mean'})
        
        ax.set_title('Peer Comparison Heatmap\n(Standardized Metrics)', 
                     fontsize=14, fontweight='bold')
        ax.set_ylabel('Financial Metrics')
        ax.set_xlabel('Companies')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/comparison_heatmap.png', dpi=300, bbox_inches='tight')
        plt.close()

    def generate_all_charts(self):
        """Generate all charts and save as PNG"""
        
        print("Generating PNG charts...")
        
        self.create_overview_chart()
        print("✓ Market overview chart created")
        
        self.create_valuation_charts()
        print("✓ Valuation charts created")
        
        self.create_profitability_charts()
        print("✓ Profitability charts created")
        
        self.create_financial_health_charts()
        print("✓ Financial health charts created")
        
        self.create_comparison_heatmap()
        print("✓ Comparison heatmap created")
        
        print(f"\nAll charts saved to '{self.output_dir}/' directory:")
        for file in os.listdir(self.output_dir):
            if file.endswith('.png'):
                print(f"  - {file}")
        
        # Summary statistics
        print(f"\n📊 Summary Statistics:")
        print(f"Companies analyzed: {len(self.df)}")
        print(f"Total market cap: ${self.df['market_cap'].sum():.1f}B IDR")
        print(f"Average P/E ratio: {self.df['pe_ratio'].mean():.1f}x")
        print(f"Average ROE: {self.df['roe'].mean():.1f}%")
        
        # UNTR specific stats
        untr_data = self.df[self.df['Ticker'] == 'UNTR'].iloc[0]
        print(f"\n🏭 UNTR Performance:")
        print(f"Market Cap Rank: {(self.df['market_cap'] >= untr_data['market_cap']).sum()}/5")
        print(f"P/E Rank: {(self.df['pe_ratio'] <= untr_data['pe_ratio']).sum()}/5 (lower is better)")
        print(f"ROE Rank: {(self.df['roe'] >= untr_data['roe']).sum()}/5 (higher is better)")

if __name__ == "__main__":
    benchmarking = PNGBenchmarking()
    benchmarking.generate_all_charts()