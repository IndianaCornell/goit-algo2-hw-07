import sys
import timeit
import matplotlib.pyplot as plt
from functools import lru_cache

sys.setrecursionlimit(2000)
 
@lru_cache(maxsize=None)
def fibonacci_lru(n):
    if n < 2:
        return n
    return fibonacci_lru(n - 1) + fibonacci_lru(n - 2)

 
def fibonacci_dict(n, cache=None):
    if cache is None:
        cache = {}
    if n in cache:
        return cache[n]
    if n < 2:
        cache[n] = n
    else:
        cache[n] = fibonacci_dict(n - 1, cache) + fibonacci_dict(n - 2, cache)
    return cache[n]

def main():
    ns = list(range(0, 401, 50)) 
    lru_times = []
    dict_times = []

    print(f"{'n':>4} {'LRU Cache Time (s)':>20} {'Dict Cache Time (s)':>20}")
    print("-" * 48)
    for n in ns:
        try:
            fibonacci_lru.cache_clear()
            t_lru = timeit.timeit(lambda: fibonacci_lru(n), number=3) / 3
            t_dict = timeit.timeit(lambda: fibonacci_dict(n), number=3) / 3
            lru_times.append(t_lru)
            dict_times.append(t_dict)
            print(f"{n:>4} {t_lru:>20.8f} {t_dict:>20.8f}")
        except RecursionError:
            print(f"{n:>4}  [RecursionError]   [RecursionError]")
            break

    # Графік
    plt.figure(figsize=(10, 5))
    plt.plot(ns[:len(lru_times)], lru_times, marker="o", label="LRU Cache (lru_cache)")
    plt.plot(ns[:len(dict_times)], dict_times, marker="s", label="Dict Cache")
    plt.xlabel("n (Fibonacci number)")
    plt.ylabel("Середній час виконання (сек.)")
    plt.title("Порівняння часу обчислення Фібоначчі: lru_cache vs dict")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
