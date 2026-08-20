import os
from log_parser import parse_mysql_slow_log
from data_analyzer import find_anomalies
import matplotlib.pyplot as plt
import seaborn as sns

def main():
    log_path = '../data/mysql-slow.log'
    
    if not os.path.exists(log_path):
        print(f"Error: Log file not found at {log_path}")
        return

    print("Parsing logs...")
    df = parse_mysql_slow_log(log_path)
    
    print("Analyzing data for anomalies...")
    anomalies = find_anomalies(df)
    
    print("\n--- Anomaly Report ---")
    print(anomalies[['query_time', 'signature']].to_string(index=False))
    
    # Visualization
    plt.figure(figsize=(10, 6))
    sns.barplot(data=anomalies, x='query_time', y='signature', palette='Reds_r')
    plt.title('Anomalous Database Queries (Execution Time)')
    plt.xlabel('Execution Time (Seconds)')
    plt.ylabel('Query Signature')
    plt.tight_layout()
    
    # Save the chart
    plt.savefig('../data/anomaly_report.png')
    print("\nReport saved to data/anomaly_report.png")

if __name__ == "__main__":
    main()