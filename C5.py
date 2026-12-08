def star_to_delta(ra, rb, rc):
    numerator = ra*rb + rb*rc + rc*ra

    rab = numerator / rc
    rbc = numerator / ra
    rca = numerator / rb

    return round(rab, 2), round(rbc, 2), round(rca, 2)


result = star_to_delta(2, 3, 4)

print("Delta resistances:", result)
