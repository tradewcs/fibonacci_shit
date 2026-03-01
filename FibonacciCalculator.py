class FibonacciCalculator:
    def __init__(self):
        self.__ARRAY_INIT_SIZE = 10_000
        self.__fib_arr = [0, 1, 1, 2, 3, 5, 8, 13, 21]
        self.__fib_calculated = len(self.__fib_arr)
        self.__fib_arr += [0] * (self.__ARRAY_INIT_SIZE - len(self.__fib_arr))

    def __ensure_capacity(self) -> None:
        if self.__fib_calculated >= len(self.__fib_arr):
            self.__fib_arr.extend([0] * len(self.__fib_arr))

    def fib(self, n: int) -> int:
        """
        Returns the n-th Fibonacci number (0-indexed).
        """
        if not isinstance(n, int) or n < 0:
            raise ValueError("n must be a non-negative integer.")

        if n <= self.__fib_calculated - 1:
            return self.__fib_arr[n]

        for i in range(self.__fib_calculated, n + 1):
            self.__ensure_capacity()
            self.__fib_arr[i] = self.__fib_arr[i - 1] + self.__fib_arr[i - 2]

        self.__fib_calculated = n
        return self.__fib_arr[n]
