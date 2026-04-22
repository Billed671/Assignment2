import time
import requests
import pandas as pd
import os

SERVER_URL = "http://server:5000/package"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(SCRIPT_DIR, "ip_addresses.csv")

def send_package(pkg):
    try:
        response = requests.post(SERVER_URL, json=pkg)
        if response.status_code == 200:
            print(f"[OK] Sent package from {pkg['ip']}")
        else:
            print(f"[FAIL] {response.status_code}")
    except Exception as e:
        print(f"[ERROR] {e}")

def main():
    df = pd.read_csv(CSV_FILE)
    df.columns = df.columns.str.strip().str.lower()
    required = ['ip address', 'latitude', 'longitude', 'timestamp', 'suspicious']
    for col in required:
        if col not in df.columns:
            raise KeyError(f"Column '{col}' not found. Available columns: {list(df.columns)}")
    df['timestamp'] = pd.to_datetime(df['timestamp'], utc=True)
    df = df.sort_values('timestamp')

    if df.empty:
        print("No data to send.")
        return
    base_time = df.iloc[0]['timestamp']
    start_real = time.time()

    for _, row in df.iterrows():
        delay = (row['timestamp'] - base_time).total_seconds()
        while time.time() - start_real < delay:
            time.sleep(0.01)

        pkg = {
            'ip': row['ip address'],
            'latitude': float(row['latitude']),
            'longitude': float(row['longitude']),
            'timestamp': row['timestamp'].isoformat(),
            'suspicious': int(row['suspicious'])
        }
        send_package(pkg)

    print("All packages sent.")

if __name__ == '__main__':
    main()