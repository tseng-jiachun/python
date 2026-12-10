import serial
import matplotlib.pyplot as plt

ser=serial.Serial("COM3",9600)
plt.ion()  # Turn on interactive mode
fig = plt.figure()

with open("data.csv", "w") as f:
    f.write("")

values = []
for i in range(100):
    if not plt.fignum_exists(fig.number):
        print("偵測到視窗關閉，停止讀取。")
        break
    v=int(ser.readline().decode().strip())
    values.append(v)
    values = values[-50:]
    with open("data.csv", "a") as f:
        if v > 800:
            f.write(f"{v}---high\n")
        else:
            f.write(f"{v}\n")
        
    plt.clf()  # Clear the current figure
    plt.title(f"now {v} avg {sum(values)//len(values)} count {i}")
    plt.axhline(800, color='orange', linestyle='--')
    plt.plot(values,linewidth=5, color='blue' if v<800 else 'red')
    plt.ylim(0, 1023)
    plt.pause(0.001)
ser.close()