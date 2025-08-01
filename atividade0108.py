pares = [G for G in range(2, 24, 2)]
print("Os números pares são:", pares)

impares = [Y for Y in range(1, 22, 2)]
print("Os números impares são:", impares)

def fibonacci(T):
    fib_sequence = [0, 1]
    for i in range(2, T):
        next_fib = fib_sequence[i-1] + fib_sequence[i-2]
        fib_sequence.append(next_fib)
    return fib_sequence
primeiros_20_fib = fibonacci(20)
print("Os primeiros 20 números da sequência de Fibonacci são:", primeiros_15_fib)