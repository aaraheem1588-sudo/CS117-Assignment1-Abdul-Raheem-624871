def decimal_to_binary(n):
    binary = ""

    while n > 0:
        rem = n % 2
        binary = str(rem) + binary
        n = n // 2

    return binary


num = int(input("Enter a positive decimal number: "))

result = decimal_to_binary(num)

print("Binary number =", result)
