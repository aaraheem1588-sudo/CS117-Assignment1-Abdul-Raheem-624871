res1 = float(input("enter the value of first resistor"))
res2 = float(input("enter the value of second resistor"))
res3 = float(input("enter the value of third resistor"))

if res1<=res2 and res1<=res3:
    print("smallest is ",res1)
elif res2<=res1 and res2<=res3:
    print("smallest is ",res2)
else:
    print("smallest is ",res3)

if res1>=res2 and res1>=res3:
    print("largest is ",res1)
elif res2>=res1 and res2>=res3:
    print("largest is ",res2)
else:
    print("largest is ",res3)
