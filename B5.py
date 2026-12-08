count1 = 0
count5 = 0
reject = 0

resistance = float(input("Enter resistance (0 to stop): "))

while resistance != 0:

    if 99.0 <= resistance <= 101.0:
        count1 = count1 + 1

    elif 95.0 <= resistance <= 105.0:
        count5 = count5 + 1

    else:
        reject = reject + 1

    resistance = float(input("Enter resistance (0 to stop): "))

print("1% tolerance resistors:", count1)
print("5% tolerance resistors:", count5)
print("Rejected resistors:", reject)
