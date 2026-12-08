A = int(input("Enter bit A: "))
B = int(input("Enter bit B: "))

if A not in (0, 1) or B not in (0, 1):
    print("Bits must be 0 or 1")
else:
    print("AND:", A and B)
    print("OR:", A or B)
    print("XOR:", A ^ B)
