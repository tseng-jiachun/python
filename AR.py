import serial
ser=serial.Serial("COM3",9600)
R2=[]
R=[]
for i in range(30):
    try:
        line=ser.readline()
        text=line.decode().strip()
        value=float(f"{int(text)/1023*5:.2f}")
        
    except ValueError:
        print("跳過壞資料")
    R.append(value)
    R2.append(text)
    if value>4.0:
        print(f"{value} --偏高")
    else:
        print(value)
ser.close()

with open("sensor_data.csv","w") as f:
    f.write("index,value,voltage\n")
    for i, value in enumerate(R):
        f.write(f"{i},{R2[i]},{value}\n")
print(f"存好共{len(R)}筆資料")
print(f"平均: {sum(R)/len(R):.2f}")
print(f"最高: {R.index(max(R))}  {max(R)}")
print(f"最低: {R.index(min(R))}  {min(R)}")