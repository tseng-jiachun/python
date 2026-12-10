import serial
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime


ser = serial.Serial('COM3', 9600)  # Replace 'COM3' with your Arduino's port

with open("multi.csv", "w") as f:
    f.write("time,sensor1,sensor2,btn\n")  # Write header
    for i in range(20):
        line = ser.readline().decode().strip()
        parts = line.split(',')
        if len(parts) !=3:
            continue  # Skip lines that don't have exactly 3 parts
        t=datetime.now().strftime("%H:%M:%S")
        f.write(f"{t},{parts[0]},{parts[1]},{parts[2]}\n")  # Write data to CSV
    ser.close()
df = pd.read_csv("multi.csv")

plt.plot(df["sensor1"], label="Sensor 1")
plt.plot(df["sensor2"], label="Sensor 2")
plt.plot(df["btn"], label="Button")
plt.legend()
plt.ylim(0, 1023)
plt.title("Sensor Data")
plt.show()
