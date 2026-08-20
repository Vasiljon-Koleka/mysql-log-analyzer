import re
import pandas as pd

def parse_mysql_slow_log(file_path):
    log_data = []
    
    # Regex to capture Query_time and the SQL statement
    time_pattern = re.compile(r'# Query_time: ([0-9.]+) ')
    
    with open(file_path, 'r') as file:
        current_time = None
        
        for line in file:
            time_match = time_pattern.search(line)
            if time_match:
                current_time = float(time_match.group(1))
            elif current_time is not None and not line.startswith('#') and line.strip():
                # Normalize query to group similar structures
                query = line.strip()
                signature = re.sub(r"'.*?'|[0-9]+", "?", query) 
                
                log_data.append({
                    'query_time': current_time,
                    'raw_query': query,
                    'signature': signature
                })
                current_time = None # Reset for the next query

    return pd.DataFrame(log_data)