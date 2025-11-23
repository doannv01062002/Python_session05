from datetime import datetime

def filter_logs_today():
    file_path = 'log.txt'
    today = datetime.now().date()
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                parts = line.strip().split(' ', 1)
                if len(parts) >= 1:
                    timestamp_str = parts[0]
                    try:
                        log_date = datetime.strptime(timestamp_str, '%Y-%m-%d').date()
                        
                        if log_date == today:
                            print(line.strip())
                    except ValueError:
                        continue
                        
    except FileNotFoundError:
        print(f"File {file_path} not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    filter_logs_today()
