import pandas as pd

def find_anomalies(df, std_multiplier=2):
    # Calculate mean and standard deviation for each query signature
    stats = df.groupby('signature')['query_time'].agg(['mean', 'std', 'count']).reset_index()
    
    # Fill NaN std values (happens if a query only runs once) with 0
    stats['std'] = stats['std'].fillna(0)
    
    # Merge stats back with the original dataframe
    analyzed_df = pd.merge(df, stats, on='signature')
    
    # Define threshold: Mean + (Multiplier * Standard Deviation)
    analyzed_df['threshold'] = analyzed_df['mean'] + (std_multiplier * analyzed_df['std'])
    
    # Anomaly condition: execution time is strictly greater than the threshold
    anomalies = analyzed_df[analyzed_df['query_time'] > analyzed_df['threshold']]
    
    # If no anomalies are found via standard deviation, fallback to top 10% slowest queries
    if anomalies.empty:
        threshold_90th = analyzed_df['query_time'].quantile(0.90)
        anomalies = analyzed_df[analyzed_df['query_time'] > threshold_90th]
        
    return anomalies