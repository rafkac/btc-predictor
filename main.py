import pandas as pd
from datetime import datetime



def analyze_15min_candles(df_1min):
    """
    Analyzes 15-minute candles and extracts price at 10-minute mark.
    
    Parameters:
    df_1min: DataFrame with columns [timestamp, open, high, low, close, volume]
    
    Returns:
    DataFrame with analysis results
    """
    
    # Ensure data is sorted by timestamp
    df_1min = df_1min.sort_values('timestamp').reset_index(drop=True)
    
    # Create 15-minute candle groups
    df_1min['candle_15min'] = df_1min['timestamp'].dt.floor('15min')
    
    results = []
    
    # Group by 15-minute periods
    for candle_start, group in df_1min.groupby('candle_15min'):
        # We need exactly 15 minutes of data
        if len(group) < 15:
            continue
            
        # Get first 15 minutes only (in case there's more)
        group = group.head(15).reset_index(drop=True)
        
        # Extract key prices
        open_price = group.iloc[0]['open']  # First minute's open
        close_price = group.iloc[-1]['close']  # Last minute's close
        price_at_10min = group.iloc[9]['close']  # 10th minute's close (index 9)
        
        # Calculate metrics
        price_diff = price_at_10min - open_price
        price_diff_pct = (price_diff / open_price) * 100
        outcome_up = 1 if close_price > open_price else 0
        
        results.append({
            'candle_start': candle_start,
            'open_price': open_price,
            'price_at_10min': price_at_10min,
            'close_price': close_price,
            'price_diff_10min': price_diff,
            'price_diff_pct_10min': price_diff_pct,
            'outcome_up': outcome_up
        })
    
    return pd.DataFrame(results)


if __name__ == "__main__":
    # Example: Load your data here
    # df_1min = pd.read_csv('your_btc_data.csv', parse_dates=['timestamp'])

    # Load the CSV (adjust path to where you saved it)
    df = pd.read_csv('btcusd_1-min_data.csv')

    # Convert timestamp to datetime (assuming it's in Unix seconds; multiply by 1000 if milliseconds)
    df['Timestamp'] = pd.to_datetime(df['Timestamp'], unit='s')
    
    # For demonstration, create sample data (replace with real data)
    print("NOTE: Replace this section with your actual data loading code!")
    print("Example format needed: timestamp, open, high, low, close, volume\n")
    
    # Uncomment below when you have real data:
    # df_results = analyze_15min_candles(df_1min)
    # bucket_stats = calculate_probabilities(df_results, bucket_size=0.1)
    # print_summary(df_results, bucket_stats)
    # fig = plot_probability_curve(bucket_stats)
    # plt.savefig('btc_15min_probability_analysis.png', dpi=300, bbox_inches='tight')
    # plt.show()