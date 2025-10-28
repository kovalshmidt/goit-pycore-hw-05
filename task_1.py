from typing import Callable

def caching_fibonacci() -> Callable[[int], int]:
    numbers = {0: 0, 1: 1}

    def fibonacci(num: int) -> int:
        nonlocal numbers

        if num not in numbers:
            newNum = fibonacci(num - 1) + fibonacci(num - 2)
            numbers[num] = newNum
        
        return numbers[num]
    return fibonacci

fib = caching_fibonacci()

print(fib(10)) # = 55
print(fib(6)) # = 8 (returns from cache)

