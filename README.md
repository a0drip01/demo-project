# Stock Price Ticker Observer Pattern Demo

A comprehensive demonstration of the Observer design pattern using a real-time stock price ticker simulation. This project showcases how multiple observer agents can react to stock price changes in different ways, demonstrating the power and flexibility of the Observer pattern.

## 🎯 Project Overview

This demo creates a stock price simulation where:
- A **Stock** (Subject) maintains its price and notifies observers when it changes
- Multiple **Observer Agents** react to price changes in different ways:
  - **LoggerAgent**: Logs price changes with timestamps
  - **TraderAgent**: Makes buy/sell decisions based on price thresholds
  - **GraphAgent**: Displays ASCII price history charts

## 🏗️ Architecture

The project demonstrates clean implementation of the Observer pattern:

```
Subject (Stock)
├── Observer Interface
├── LoggerAgent (Concrete Observer)
├── TraderAgent (Concrete Observer)
└── GraphAgent (Concrete Observer)
```

## 📁 Project Structure

```
demo-project/
├── main.py          # Main demo orchestrator
├── stock.py         # Stock class (Subject implementation)
├── observers.py     # Observer classes (LoggerAgent, TraderAgent, GraphAgent)
├── requirements.txt # Python dependencies
├── dev_setup.md     # Development setup guide
├── README.md        # This file
└── venv/           # Virtual environment
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip package manager

### Setup and Run

1. **Clone and navigate to the project:**
   ```bash
   cd demo-project
   ```

2. **Create and activate virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the demo:**
   ```bash
   python main.py
   ```

5. **Stop the demo:**
   - Press `Ctrl+C` for graceful shutdown

## 🎮 Demo Features

### Real-time Price Simulation
- Realistic price movements using random walk algorithm
- 80% small changes (±5%), 20% larger changes (±15%)
- Configurable update intervals and demo duration

### Multiple Observer Types

#### 📝 LoggerAgent
- Logs all price changes with timestamps
- Simple audit trail of price movements

#### 🤖 TraderAgent  
- Automated buy/sell signals based on price thresholds
- Configurable buy threshold (default: 95% of initial price)
- Configurable sell threshold (default: 105% of initial price)
- Position tracking (long/short/neutral)

#### 📊 GraphAgent
- Real-time ASCII price chart
- Rolling history of last 15-20 price points
- Visual price range and trend indication

### Graceful Shutdown
- Ctrl+C handling for clean demo termination
- Final summary with statistics and performance metrics

## 🔧 Customization

The demo is easily customizable through the main function parameters:

```python
demo = StockTickerDemo(
    stock_symbol="TECH",      # Stock symbol to display
    initial_price=150.00,     # Starting price
    update_interval=3.0,      # Seconds between updates
    duration_minutes=10.0     # Total demo runtime
)
```

## 📈 Sample Output

```
============================================================
🎯 STOCK PRICE TICKER - OBSERVER PATTERN DEMO
============================================================
Stock: TECH
Initial Price: $150.00
Update Interval: 3.0s
Demo Duration: 10.0 minutes

📎 Registering Observers...
Observer attached to TECH
Observer attached to TECH  
Observer attached to TECH

🚀 Starting price simulation for TECH...
------------------------------------------------------------
TECH: $150.00 -> $152.97
[PriceLogger] Stock TECH: $152.97 at 2025-09-29 12:29:46

TECH: $152.97 -> $174.05
[PriceLogger] Stock TECH: $174.05 at 2025-09-29 12:29:49
[AutoTrader] 🔴 SELL signal for TECH at $174.05 (threshold: $160.62)

[PriceChart] Price History for TECH
Range: $152.97 - $174.05
┌──┐
│ ●│
│  │
│  │
│  │
│  │
│  │
│  │
│  │
│  │
│● │
└──┘
Current: $174.05
```

## 🧠 Design Pattern Benefits Demonstrated

1. **Loose Coupling**: Stock doesn't need to know about specific observer implementations
2. **Dynamic Relationships**: Observers can be added/removed at runtime
3. **Open/Closed Principle**: New observer types can be added without modifying existing code
4. **Separation of Concerns**: Each observer has a single, well-defined responsibility

## 🎓 Educational Value

This demo is perfect for:
- Understanding the Observer pattern in action
- Seeing real-time multi-observer notifications
- Learning about subject-observer decoupling
- Demonstrating clean Python architecture
- Teaching design pattern benefits through practical example

## 🔄 Extending the Demo

Easy extensions you could add:
- **AlertAgent**: Send notifications when price hits specific levels
- **FileAgent**: Log price history to CSV files
- **MultiStockDemo**: Track multiple stocks simultaneously
- **WebAgent**: Send price updates to a web dashboard
- **StatisticsAgent**: Calculate moving averages and volatility

## 📚 Technical Implementation

- **Abstract Base Classes**: Clean interface definitions using `abc` module
- **Type Hints**: Full type annotation for better code clarity
- **Signal Handling**: Graceful shutdown with SIGINT handling
- **Error Handling**: Robust price validation and edge case management
- **Modular Design**: Separate modules for concerns (stock, observers, main)

---

**Author**: GitHub Copilot  
**Pattern**: Observer Pattern  
**Language**: Python 3.8+  
**Purpose**: Educational demonstration of design patterns