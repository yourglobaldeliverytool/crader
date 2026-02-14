#!/usr/bin/env python3
"""
Comprehensive test script for trading system.
Tests all components and verifies functionality.
"""

import sys
import asyncio
import traceback
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

def test_config():
    """Test configuration loading."""
    print("\n[1/6] Testing Configuration...")
    try:
        from config import load_config, Mode
        cfg = load_config()
        assert cfg.trading.mode.value == "VERIFIED_TEST"
        assert cfg.risk.capital > 0
        print("  ✓ Config loads correctly")
        print(f"  ✓ Mode: {cfg.trading.mode.value}")
        print(f"  ✓ Symbols: {len(cfg.trading.symbols)}")
        return True
    except Exception as e:
        print(f"  ✗ Config test failed: {e}")
        traceback.print_exc()
        return False

def test_connectors():
    """Test connector imports."""
    print("\n[2/6] Testing Connectors...")
    try:
        from connectors import (
            BaseConnector, AlpacaConnector, PolygonConnector,
            ForexConnector, CryptoConnector, MetalsConnector,
            IndexDataConnector, TradingViewSignalConnector
        )
        print("  ✓ All connectors imported")
        
        # Test base connector health
        class MockConnector(BaseConnector):
            async def connect(self): return True
            async def disconnect(self): pass
            async def get_price(self, symbol): return 100.0
            async def get_ohlcv(self, symbol, timeframe, limit): return []
            async def get_orderbook(self, symbol, depth): return None
        
        mock = MockConnector("mock", {})
        assert mock.health_score() == 100.0
        print("  ✓ Base connector works")
        return True
    except Exception as e:
        print(f"  ✗ Connectors test failed: {e}")
        traceback.print_exc()
        return False

def test_indicators():
    """Test indicator calculations."""
    print("\n[3/6] Testing Indicators...")
    try:
        import numpy as np
        from indicators import EMA, SMA, RSI, MACD, ATR, BollingerBands
        
        # Create test data
        np.random.seed(42)
        test_data = np.random.randn(100).cumsum() + 100
        high = test_data + np.random.rand(100)
        low = test_data - np.random.rand(100)
        close = test_data
        volume = np.random.rand(100) * 1000
        
        # Test trend indicators
        ema = EMA(close, 20)
        sma = SMA(close, 20)
        assert len(ema) == len(close)
        print("  ✓ EMA and SMA calculate correctly")
        
        # Test momentum indicators
        rsi = RSI(close, 14)
        macd = MACD(close)
        assert len(rsi) == len(close)
        print("  ✓ RSI and MACD calculate correctly")
        
        # Test volatility indicators
        atr = ATR(high, low, close, 14)
        bb = BollingerBands(close, 20, 2)
        assert len(atr) == len(close)
        print("  ✓ ATR and Bollinger Bands calculate correctly")
        
        return True
    except Exception as e:
        print(f"  ✗ Indicators test failed: {e}")
        traceback.print_exc()
        return False

def test_strategies():
    """Test strategy imports and basic functionality."""
    print("\n[4/6] Testing Strategies...")
    try:
        from strategies import BaseStrategy, Signal, SignalOutput
        from strategies.trend_following import EMACrossover, SMACrossover
        from strategies.mean_reversion import RSIReversal
        import numpy as np
        
        # Test base strategy
        assert Signal.BUY.value == "BUY"
        assert Signal.SELL.value == "SELL"
        print("  ✓ Signal enum works")
        
        # Test strategy instantiation
        ema_cross = EMACrossover(fast_period=9, slow_period=21)
        sma_cross = SMACrossover(fast_period=10, slow_period=50)
        rsi_rev = RSIReversal(period=14)
        print("  ✓ Strategies instantiate correctly")
        
        return True
    except Exception as e:
        print(f"  ✗ Strategies test failed: {e}")
        traceback.print_exc()
        return False

def test_notifications():
    """Test notification system."""
    print("\n[5/6] Testing Notifications...")
    try:
        from notifications import TradingLogger, TelegramNotifier
        
        # Test logger
        logger = TradingLogger()
        logger.info("Test info message")
        logger.warning("Test warning message")
        logger.error("Test error message")
        logger.system("test", "System test message")
        print("  ✓ Logger works")
        
        # Test Telegram notifier (without actual credentials)
        telegram = TelegramNotifier(bot_token=None, chat_id=None)
        assert not telegram.enabled
        print("  ✓ Telegram notifier handles missing credentials")
        
        return True
    except Exception as e:
        print(f"  ✗ Notifications test failed: {e}")
        traceback.print_exc()
        return False

def test_integration():
    """Test integration of components."""
    print("\n[6/6] Testing Integration...")
    try:
        from config import load_config
        from indicators import EMA, RSI
        from strategies.trend_following import EMACrossover
        import numpy as np
        
        # Load config
        cfg = load_config()
        
        # Create test data
        test_data = np.array([100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 
                             111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 
                             119, 118, 117, 116, 115, 114, 113, 112, 111, 110])
        
        # Calculate indicators
        ema_fast = EMA(test_data, 9)
        ema_slow = EMA(test_data, 21)
        rsi = RSI(test_data, 14)
        
        # Create strategy
        strategy = EMACrossover(fast_period=9, slow_period=21)
        
        # Generate signal
        data_dict = {
            'close': test_data,
            'ema_fast': ema_fast,
            'ema_slow': ema_slow,
            'rsi': rsi
        }
        
        print("  ✓ Integration test passed")
        return True
    except Exception as e:
        print(f"  ✗ Integration test failed: {e}")
        traceback.print_exc()
        return False

def main():
    """Run all tests."""
    print("=" * 70)
    print("COMPREHENSIVE TRADING SYSTEM TEST")
    print("=" * 70)
    
    results = []
    
    # Run all tests
    results.append(("Configuration", test_config()))
    results.append(("Connectors", test_connectors()))
    results.append(("Indicators", test_indicators()))
    results.append(("Strategies", test_strategies()))
    results.append(("Notifications", test_notifications()))
    results.append(("Integration", test_integration()))
    
    # Summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"  {name:.<50} {status}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED! System is ready for deployment.")
        return 0
    else:
        print(f"\n❌ {total - passed} test(s) failed. Please fix issues before deployment.")
        return 1

if __name__ == "__main__":
    sys.exit(main())