import csv
import random
import time
from datetime import datetime

# Setup variables
max_temp = 35.0
min_moisture = 30.0
filename = "sensor_logs.csv"

def setup_csv_file():
    try:
        with open(filename, 'x', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["Timestamp", "Temperature", "Humidity", "Moisture", "Status"])
    except FileExistsError:
        pass

def get_sensor_data():
    temp = round(random.uniform(22.0, 38.0), 1)
    humidity = round(random.uniform(45.0, 75.0), 1)
    moisture = round(random.uniform(20.0, 55.0), 1)
    return temp, humidity, moisture

def save_to_csv(timestamp, t, h, m, current_status):
    with open(filename, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, t, h, m, current_status])

def start_monitoring(total_runs=10):
    setup_csv_file()
    print(f"System active. Writing data to {filename}...\n")
    
    # Initialize status as a list before the loop starts
    status = []
    
    for i in range(total_runs):
        temp, humidity, moisture = get_sensor_data()
        
        # Append directly to the list
        if temp > max_temp and moisture < min_moisture:
            status.append("CRITICAL: HOT & DRY")
        elif temp > max_temp:
            status.append("ALERT: HIGH TEMP")
        elif moisture < min_moisture:
            status.append("ALERT: LOW MOISTURE")
        else:
            status.append("NORMAL")

        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Use status[-1] directly to print and save without creating a new variable
        print(f"[{current_time}] Loop {i+1} -> Temp: {temp}C | Humid: {humidity}% | Moist: {moisture}% | Status: {status[-1]}")
        save_to_csv(current_time, temp, humidity, moisture, status[-1])
        time.sleep(1)
        
    print("\n--- Final Status List Summary ---")
    print(status)

if __name__ == "__main__":
    start_monitoring(total_runs=10)