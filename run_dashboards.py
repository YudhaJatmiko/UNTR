#%%
#!/usr/bin/env python3
"""
UNTR Financial Analysis - Interactive Dashboard Launcher
========================================================

This script provides easy access to all interactive financial analysis dashboards
for professional consulting and investment management.

Available Dashboards:
1. Benchmarking Dashboard - Peer comparison and competitive analysis
2. Financial Modeling - Advanced modeling and valuation analysis  
3. Investment Memo Generator - Professional investment documentation
4. Portfolio Management - Real-time portfolio monitoring and analytics

Usage:
    python run_dashboards.py

Author: Financial Analysis Team
Date: August 2025
"""

import subprocess
import sys
import os
from datetime import datetime

def print_header():
    """Print application header"""
    print("=" * 70)
    print("🏭 UNTR FINANCIAL ANALYSIS - INTERACTIVE DASHBOARDS")
    print("=" * 70)
    print("Professional Financial Consulting & Investment Management Tools")
    print(f"Last updated: {datetime.now().strftime('%B %d, %Y')}")
    print("-" * 70)

def check_requirements():
    """Check if required packages are installed"""
    required_packages = [
        'streamlit', 'plotly', 'pandas', 'numpy', 
        'matplotlib', 'seaborn', 'yfinance'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("⚠️  Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n📦 Please install missing packages:")
        print("   pip install -r requirements.txt")
        return False
    
    return True

def run_dashboard(dashboard_file, title, description, port=8501):
    """Run a specific dashboard"""
    print(f"\n🚀 Launching {title}...")
    print(f"📝 {description}")
    print(f"🌐 Dashboard will open at: http://localhost:{port}")
    print("⏹️  Press Ctrl+C to stop the dashboard")
    print("-" * 50)
    
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", 
            dashboard_file, "--server.port", str(port)
        ], check=True)
    except KeyboardInterrupt:
        print("\n✋ Dashboard stopped by user")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error running dashboard: {e}")
    except FileNotFoundError:
        print(f"\n❌ Dashboard file not found: {dashboard_file}")

def show_menu():
    """Display the main menu"""
    dashboards = {
        "1": {
            "file": "interactive_benchmarking.py",
            "title": "Benchmarking Dashboard",
            "description": "Peer comparison, competitive analysis, and industry benchmarking",
            "port": 8501
        },
        "2": {
            "file": "interactive_financial_modeling.py", 
            "title": "Financial Modeling & Analysis",
            "description": "Advanced financial modeling, valuation, and scenario analysis",
            "port": 8502
        },
        "3": {
            "file": "interactive_memo_generator.py",
            "title": "Investment Memo Generator", 
            "description": "Professional investment memos and pitch deck generation",
            "port": 8503
        },
        "4": {
            "file": "interactive_portfolio_management.py",
            "title": "Portfolio Management",
            "description": "Real-time portfolio monitoring, risk analytics, and performance attribution",
            "port": 8504
        }
    }
    
    print("\n📊 Available Dashboards:")
    print("-" * 30)
    
    for key, dashboard in dashboards.items():
        print(f"{key}. {dashboard['title']}")
        print(f"   {dashboard['description']}")
        print(f"   Port: {dashboard['port']}")
        print()
    
    print("5. Run All Dashboards (Multi-port)")
    print("0. Exit")
    print("-" * 30)
    
    return dashboards

def run_all_dashboards(dashboards):
    """Run all dashboards simultaneously"""
    print("\n🚀 Launching all dashboards simultaneously...")
    print("📊 This will open multiple browser tabs/windows")
    
    processes = []
    
    for key, dashboard in dashboards.items():
        print(f"Starting {dashboard['title']} on port {dashboard['port']}...")
        
        try:
            process = subprocess.Popen([
                sys.executable, "-m", "streamlit", "run",
                dashboard['file'], "--server.port", str(dashboard['port'])
            ])
            processes.append((process, dashboard['title'], dashboard['port']))
            
        except FileNotFoundError:
            print(f"❌ Error: {dashboard['file']} not found")
    
    if processes:
        print("\n✅ All dashboards launched successfully!")
        print("\n🌐 Access URLs:")
        for _, title, port in processes:
            print(f"   • {title}: http://localhost:{port}")
        
        print("\n⏹️  Press Ctrl+C to stop all dashboards")
        
        try:
            # Wait for user interrupt
            input("\nPress Enter to stop all dashboards...")
        except KeyboardInterrupt:
            pass
        
        print("\n🛑 Stopping all dashboards...")
        for process, title, _ in processes:
            process.terminate()
            print(f"   Stopped {title}")

def show_dashboard_info():
    """Show information about the dashboards"""
    info = """
📊 DASHBOARD INFORMATION
========================

1. BENCHMARKING DASHBOARD
   • Peer comparison analysis with Indonesian mining companies
   • Valuation metrics comparison (P/E, P/B, ROE, etc.)
   • Financial health scorecards
   • Interactive charts and tables
   
2. FINANCIAL MODELING & ANALYSIS
   • Historical financial statements analysis
   • Comprehensive ratio analysis
   • DCF and multiple valuation models
   • Sensitivity and scenario analysis
   
3. INVESTMENT MEMO GENERATOR
   • Professional investment memo creation
   • Executive summary and business analysis
   • Risk assessment and recommendations
   • Downloadable reports and presentations
   
4. PORTFOLIO MANAGEMENT
   • Real-time portfolio monitoring
   • Performance attribution analysis
   • Risk analytics and VaR calculations
   • Rebalancing recommendations and alerts

🔧 TECHNICAL REQUIREMENTS
=========================
• Python 3.8+
• Streamlit framework
• Plotly for interactive visualizations
• Pandas, NumPy for data processing
• All requirements listed in requirements.txt

💡 USAGE TIPS
=============
• Each dashboard runs on a different port for simultaneous access
• Use browser bookmarks for quick access to specific dashboards
• Data is refreshed each time you reload the dashboard
• All visualizations are interactive - hover, zoom, and filter
• Export capabilities available for charts and reports
    """
    
    print(info)

def main():
    """Main application entry point"""
    print_header()
    
    # Check requirements
    if not check_requirements():
        return
    
    print("✅ All required packages are installed")
    
    while True:
        dashboards = show_menu()
        
        try:
            choice = input("\nSelect dashboard (0-5) or 'i' for info: ").strip().lower()
            
            if choice == '0' or choice == 'exit':
                print("\n👋 Thank you for using UNTR Financial Analysis Dashboards!")
                break
                
            elif choice == 'i' or choice == 'info':
                show_dashboard_info()
                continue
                
            elif choice == '5':
                run_all_dashboards(dashboards)
                
            elif choice in dashboards:
                dashboard = dashboards[choice]
                run_dashboard(
                    dashboard['file'],
                    dashboard['title'], 
                    dashboard['description'],
                    dashboard['port']
                )
                
            else:
                print("❌ Invalid choice. Please select 0-5 or 'i' for info.")
                
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    main()
# %%
