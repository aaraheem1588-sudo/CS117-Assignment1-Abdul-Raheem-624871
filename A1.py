voltage = float(input("Enter the voltage in volts:"))
resistance = float(input("Enter the resistance in ohms:"))
current = voltage/resistance

if(resistance <= 0):
    print("invalid resistance")
elif(current > 2):
    print("fuse will blow")
else:
    print("circuit is safe")
