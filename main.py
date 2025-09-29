"""
Stock Price Ticker Observer Pattern Demo

This module contains the main orchestrator for demonstrating the Observer pattern
with a stock price ticker simulation.
"""

import time
import signal
import sys
from stock import Stock
from observers import LoggerAgent, TraderAgent, GraphAgent


class StockTickerDemo:
    """
    Main demo class that orchestrates the stock price ticker simulation.
    """
    
    def __init__(self, stock_symbol: str = "DEMO", initial_price: float = 100.0, 
                 update_interval: float = 2.0, duration_minutes: float = 15.0):
        """
        Initialize the demo with configuration parameters.
        
        Args:
            stock_symbol: Symbol for the demo stock
            initial_price: Starting price for the stock
            update_interval: Seconds between price updates
            duration_minutes: How long to run the demo (in minutes)
        """
        self.stock_symbol = stock_symbol
        self.initial_price = initial_price
        self.update_interval = update_interval
        self.duration_seconds = duration_minutes * 60
        self.running = True
        
        # Set up signal handler for graceful shutdown
        signal.signal(signal.SIGINT, self._signal_handler)
    
    def _signal_handler(self, signum, frame):
        """Handle Ctrl+C gracefully."""
        print("\n\n🛑 Graceful shutdown initiated...")
        self.running = False
    
    def run(self):
        """Run the main demo."""
        print("=" * 60)
        print("🎯 STOCK PRICE TICKER - OBSERVER PATTERN DEMO")
        print("=" * 60)
        print(f"Stock: {self.stock_symbol}")
        print(f"Initial Price: ${self.initial_price:.2f}")
        print(f"Update Interval: {self.update_interval}s")
        print(f"Demo Duration: {self.duration_seconds/60:.1f} minutes")
        print("\nPress Ctrl+C to stop the demo gracefully")
        print("=" * 60)
        
        # Create the stock (Subject)
        stock = Stock(self.stock_symbol, self.initial_price)
        
        # Create observers
        logger = LoggerAgent("PriceLogger")
        trader = TraderAgent("AutoTrader")
        graph = GraphAgent("PriceChart", history_size=15)
        
        # Attach observers to the stock
        print("\n📎 Registering Observers...")
        stock.attach(logger)
        stock.attach(trader)
        stock.attach(graph)
        
        print(f"\n🚀 Starting price simulation for {self.stock_symbol}...")
        print("-" * 60)
        
        start_time = time.time()
        update_count = 0
        
        try:
            while self.running and (time.time() - start_time) < self.duration_seconds:
                # Simulate price change
                stock.simulate_price_change()
                update_count += 1
                
                # Wait for next update
                time.sleep(self.update_interval)
            
            # Demo completed normally
            if self.running:
                print("\n⏰ Demo time completed!")
            
        except KeyboardInterrupt:
            print("\n🛑 Demo stopped by user")
        
        # Final summary
        elapsed_time = time.time() - start_time
        print("\n" + "=" * 60)
        print("📊 DEMO SUMMARY")
        print("=" * 60)
        print(f"Stock: {stock.symbol}")
        print(f"Final Price: ${stock.price:.2f}")
        print(f"Initial Price: ${self.initial_price:.2f}")
        price_change = ((stock.price - self.initial_price) / self.initial_price) * 100
        print(f"Price Change: {price_change:+.2f}%")
        print(f"Updates Processed: {update_count}")
        print(f"Runtime: {elapsed_time:.1f} seconds")
        print(f"Observers: {len(stock._observers)} active")
        print("\n✅ Observer Pattern Demo Complete!")


def main():
    """Main demo function"""
    # Demo configuration - easily customizable
    demo = StockTickerDemo(
        stock_symbol="TECH",
        initial_price=150.00,
        update_interval=3.0,     # 3 seconds between updates
        duration_minutes=10.0    # Run for 10 minutes
    )
    
    demo.run()


if __name__ == "__main__":
    main()