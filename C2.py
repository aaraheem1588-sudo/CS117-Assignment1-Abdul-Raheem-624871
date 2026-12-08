def parallel_resistance(resistors):
    total = 0

    for r in resistors:
        total = total + (1/r)

    req = 1/total
    return req


resistors = [6, 3, 2]

result = parallel_resistance(resistors)

print("Equivalent parallel resistance =", result, "ohms")
