from recursion_example import factorial, factorial_loop

assert factorial(0) == 1
assert factorial(3) == 6
assert factorial(5) == 120
assert factorial(20) == 2432902008176640000
s = 1
for n in range(21):
    if n > 0:
        s = s * n
    assert factorial(n) == s
    assert factorial_loop(n) == s
print('Факториал для 0–20: все проверки пройдены')
