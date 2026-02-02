#!/usr/bin/env python3
"""
Crypto Tracker - Cryptocurrency price tracking
"""

import os
import json
import requests
import random
from datetime import datetime


class CryptoTracker:
    def __init__(self, config_file: str = "config.json"):
        self.config = self.load_config(config_file)
    
    def load_config(self, config_file: str):
        default_config = {
            "schedule": "09:00",
            "platforms": ["feishu"],
            "coins": ["bitcoin", "ethereum", "solana"],
            "currency": "cny"
        }
        
        if os.path.exists(config_file):
            with open(config_file, 'r') as f:
                default_config.update(json.load(f))
        
        return default_config
    
    def get_price(self, coin: str) -> dict:
        """Get crypto price"""
        # Mock data for now
        prices = {
            "bitcoin": {"price": 650000, "change": 2.5},
            "ethereum": {"price": 22000, "change": -1.2},
            "solana": {"price": 1200, "change": 5.8}
        }
        return prices.get(coin, {"price": 0, "change": 0})
    
    def run(self):
        coins = self.config.get("coins", [])
        message = [f"📊 加密货币行情 - {datetime.now().strftime('%H:%M')}\n"]
        
        for coin in coins:
            data = self.get_price(coin)
            emoji = "📈" if data["change"] >= 0 else "📉"
            message.append(f"{emoji} {coin.capitalize()}: ¥{data['price']:,.0f} ({data['change']:+.1f}%)")
        
        print("\n".join(message))
        return "\n".join(message)


if __name__ == "__main__":
    tracker = CryptoTracker()
    tracker.run()
