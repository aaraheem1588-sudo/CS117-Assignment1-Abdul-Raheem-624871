n = int(input("Enter the number of resistors: "))

total = 0

for i in range(1, n+1):
    r = float(input("Enter resistance of resistor: "))
    total = total + r

print("Total series resistance =", total, "ohms")
