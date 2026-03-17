def pow_rec(base, exp):
    if exp == 0:
        return 1
    return base * pow_rec(base, exp - 1)


base = int(input("Число: "))
exp = int(input("Степень: "))
print(f"Результат: {pow_rec(base, exp)}")
