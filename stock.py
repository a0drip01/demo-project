"""
Stock class implementing the Subject pattern for the Observer Pattern Demo.

This module contains the Stock class that acts as the Subject in the Observer pattern,
managing stock price changes and notifying registered observers.
"""

from abc import ABC, abstractmethod
from typing import List
import random
import time


class Subject(ABC):
    """
    Abstract base class for subjects in the Observer pattern.
    
    Subjects maintain a list of observers and notify them when state changes occur.
    """
    
    @abstractmethod
    def attach(self, observer):
        """
        Attach an observer to the subject.
        
        Args:
            observer: The observer to attach
        """
        pass
    
    @abstractmethod
    def detach(self, observer):
        """
        Detach an observer from the subject.
        
        Args:
            observer: The observer to detach
        """
        pass
    
    @abstractmethod
    def notify(self):
        """
        Notify all attached observers of a state change.
        """
        pass


class Stock(Subject):
    """
    Concrete implementation of Subject representing a stock with price tracking.
    
    Maintains a list of observers and notifies them when the stock price changes.
    """
    
    def __init__(self, symbol: str, initial_price: float):
        """
        Initialize the stock with a symbol and initial price.
        
        Args:
            symbol: Stock symbol (e.g., 'AAPL', 'GOOGL')
            initial_price: Initial stock price
        """
        self._symbol = symbol
        self._price = initial_price
        self._observers: List = []
        
    @property
    def symbol(self) -> str:
        """Get the stock symbol."""
        return self._symbol
    
    @property 
    def price(self) -> float:
        """Get the current stock price."""
        return self._price
    
    def attach(self, observer):
        """
        Attach an observer to receive price change notifications.
        
        Args:
            observer: Observer instance to attach
        """
        if observer not in self._observers:
            self._observers.append(observer)
            print(f"Observer attached to {self._symbol}")
    
    def detach(self, observer):
        """
        Detach an observer from receiving notifications.
        
        Args:
            observer: Observer instance to detach
        """
        if observer in self._observers:
            self._observers.remove(observer)
            print(f"Observer detached from {self._symbol}")
    
    def notify(self):
        """
        Notify all attached observers of a price change.
        """
        for observer in self._observers:
            observer.update(self)
    
    def update_price(self, new_price: float):
        """
        Update the stock price and notify observers.
        
        Args:
            new_price: The new stock price
        """
        old_price = self._price
        self._price = new_price
        print(f"{self._symbol}: ${old_price:.2f} -> ${new_price:.2f}")
        self.notify()
    
    def simulate_price_change(self):
        """
        Simulate a realistic price change using random walk with occasional larger moves.
        
        Price changes are typically within +/- 5% with occasional larger moves up to +/- 15%.
        """
        # 80% chance of small movement (+/- 5%), 20% chance of larger movement (+/- 15%)
        if random.random() < 0.8:
            # Small movement: +/- 5%
            change_percent = random.uniform(-0.05, 0.05)
        else:
            # Larger movement: +/- 15%
            change_percent = random.uniform(-0.15, 0.15)
        
        # Calculate new price
        price_change = self._price * change_percent
        new_price = max(0.01, self._price + price_change)  # Ensure price doesn't go below $0.01
        
        self.update_price(new_price)