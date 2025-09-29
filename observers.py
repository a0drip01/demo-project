"""
Observer classes for the Stock Price Ticker Observer Pattern Demo.

This module contains various observer implementations:
- LoggerAgent: Logs price changes with timestamps
- TraderAgent: Makes buy/sell decisions based on price thresholds
- GraphAgent: Displays ASCII price history graph
"""

from abc import ABC, abstractmethod
from datetime import datetime


class Observer(ABC):
    """
    Abstract base class for observers in the Observer pattern.
    
    All concrete observers must implement the update method to receive
    notifications from subjects they are observing.
    """
    
    @abstractmethod
    def update(self, subject):
        """
        Called when the subject being observed changes state.
        
        Args:
            subject: The subject that triggered the update notification
        """
        pass


class LoggerAgent(Observer):
    """
    Observer that logs stock price changes with timestamps.
    
    This agent maintains a simple log of all price changes for the stocks it observes.
    """
    
    def __init__(self, name: str = "Logger"):
        """
        Initialize the logger agent.
        
        Args:
            name: Name identifier for this logger
        """
        self.name = name
    
    def update(self, subject):
        """
        Log the current stock price with timestamp.
        
        Args:
            subject: The stock that triggered the update
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{self.name}] Stock {subject.symbol}: ${subject.price:.2f} at {timestamp}")


class TraderAgent(Observer):
    """
    Observer that makes buy/sell decisions based on price thresholds.
    
    This agent simulates a simple trading strategy based on configurable
    buy and sell price thresholds.
    """
    
    def __init__(self, name: str = "Trader", buy_threshold: float = None, sell_threshold: float = None):
        """
        Initialize the trader agent with buy/sell thresholds.
        
        Args:
            name: Name identifier for this trader
            buy_threshold: Price below which to trigger buy signal (if None, uses 95% of initial price)
            sell_threshold: Price above which to trigger sell signal (if None, uses 105% of initial price)
        """
        self.name = name
        self.buy_threshold = buy_threshold
        self.sell_threshold = sell_threshold
        self.initial_price = None
        self.position = 0  # 0 = no position, 1 = long, -1 = short
    
    def update(self, subject):
        """
        Analyze price and make trading decisions.
        
        Args:
            subject: The stock that triggered the update
        """
        # Set initial price and thresholds on first update
        if self.initial_price is None:
            self.initial_price = subject.price
            if self.buy_threshold is None:
                self.buy_threshold = self.initial_price * 0.95  # Buy if price drops 5%
            if self.sell_threshold is None:
                self.sell_threshold = self.initial_price * 1.05  # Sell if price rises 5%
        
        current_price = subject.price
        
        # Trading logic
        if current_price <= self.buy_threshold and self.position <= 0:
            self.position = 1
            print(f"[{self.name}] 🟢 BUY signal for {subject.symbol} at ${current_price:.2f} (threshold: ${self.buy_threshold:.2f})")
        elif current_price >= self.sell_threshold and self.position >= 0:
            self.position = -1
            print(f"[{self.name}] 🔴 SELL signal for {subject.symbol} at ${current_price:.2f} (threshold: ${self.sell_threshold:.2f})")


class GraphAgent(Observer):
    """
    Observer that displays an ASCII price history graph.
    
    This agent maintains a rolling history of the last 20 price points
    and displays them as a simple ASCII graph.
    """
    
    def __init__(self, name: str = "Graph", history_size: int = 20):
        """
        Initialize the graph agent.
        
        Args:
            name: Name identifier for this graph agent
            history_size: Number of price points to keep in history
        """
        self.name = name
        self.history_size = history_size
        self.price_history = []
    
    def update(self, subject):
        """
        Update price history and display ASCII graph.
        
        Args:
            subject: The stock that triggered the update
        """
        # Add current price to history
        self.price_history.append(subject.price)
        
        # Keep only the last N prices
        if len(self.price_history) > self.history_size:
            self.price_history.pop(0)
        
        # Display graph if we have enough data points
        if len(self.price_history) >= 2:
            self._display_graph(subject.symbol)
    
    def _display_graph(self, symbol: str):
        """
        Display an ASCII graph of the price history.
        
        Args:
            symbol: Stock symbol for the graph title
        """
        if not self.price_history:
            return
        
        # Calculate graph parameters
        min_price = min(self.price_history)
        max_price = max(self.price_history)
        price_range = max_price - min_price
        
        # Avoid division by zero
        if price_range == 0:
            price_range = 1
        
        # Graph dimensions
        graph_height = 10
        graph_width = len(self.price_history)
        
        print(f"\n[{self.name}] Price History for {symbol}")
        print(f"Range: ${min_price:.2f} - ${max_price:.2f}")
        print("┌" + "─" * graph_width + "┐")
        
        # Draw graph from top to bottom
        for row in range(graph_height):
            line = "│"
            threshold = max_price - (row / (graph_height - 1)) * price_range
            
            for price in self.price_history:
                if abs(price - threshold) <= price_range / (graph_height * 2):
                    line += "●"
                else:
                    line += " "
            line += "│"
            print(line)
        
        print("└" + "─" * graph_width + "┘")
        print(f"Current: ${self.price_history[-1]:.2f}\n")