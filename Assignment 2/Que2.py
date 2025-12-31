def power(base, exponent):
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)

print("2^7 =", power(2, 7))
print("3^8 =", power(3, 8))