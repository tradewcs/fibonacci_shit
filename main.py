from FibonacciCalculator import FibonacciCalculator

fc = FibonacciCalculator()
n = 1_000
phi = fc.fib(n + 1) / fc.fib(n)
print(phi)
