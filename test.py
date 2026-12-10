import serial
from datetime import datetime
import matplotlib.pyplot as plt

ser = serial.Serial('COM3', 9600)
plt.ion()
values = []
times = []

with open("log.csv", "w") as f:
    f.write("Time,Value\n")
    for i in range(300):
        try:
            v = int(ser.readline().decode().strip())
        except ValueError:
            continue
        t = datetime.now().strftime("%H:%M:%S")
        f.write(f"{t},{v}\n")
        values.append(v)
        times.append(t)
        values = values[-50:]
        times = times[-50:]
        plt.clf()
        plt.grid()
        plt.plot(times, values)
        plt.xticks(rotation=45)
        plt.ylim(0,1023)
        plt.pause(0.05)
ser.close()
