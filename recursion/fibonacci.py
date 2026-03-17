def fib(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)


k = int(input("Введите какое число последовательности Фибоначчи вам необходимо: "))
print(f"Число Фибоначчи: {fib(k)}")
