
# BTC Predictor

A machine learning model that predicts Bitcoin candle direction for Polymarket betting.

## Overview

This project uses historical Bitcoin data to predict whether the next 15-minute candle will close up or down. The model identifies favorable odds on Polymarket by detecting when market prices diverge from predicted probabilities, creating a profitable trading edge.

## Features

- **15-minute candle predictions** - Real-time forecasting of Bitcoin price direction
- **ML-based analysis** - Trained on historical data patterns
- **Polymarket integration** - Ready for bot implementation
- **Dynamic edge detection** - Identifies mispriced odds

## Use Cases

- Automated Polymarket betting strategies
- Market opportunity identification
- Risk-adjusted position sizing

## Requirements

- Python 3.8+
- Historical Bitcoin OHLCV data
- Polymarket API access (for bot integration)

## Getting Started

```bash
# Clone and install dependencies
pip install -r requirements.txt

# Train and run predictions
python predictor.py
```
