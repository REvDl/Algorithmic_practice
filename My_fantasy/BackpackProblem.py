import random
import time
from functools import wraps

def backpack_bruteforce(items: list[tuple[int, int]], capacity: int) -> tuple[int, list[int]]:
    n = len(items)
    best_value = 0
    best_items = []

    for mask in range(1 << n):
        curr_weight = 0
        curr_value = 0
        curr_items = []
        for i in range(n):
            if (mask >> i) & 1:
                weight, value = items[i]
                curr_weight += weight
                curr_value += value
                curr_items.append(i + 1)

        if curr_weight <= capacity and curr_value > best_value:
            best_value = curr_value
            best_items = curr_items

    return best_value, best_items


def backpack_dp(items: list[tuple[int, int]], capacity: int) -> list[list[int]]:
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i, (weight, value) in enumerate(items, 1):
        for w in range(capacity + 1):
            if weight <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - weight] + value)
            else:
                dp[i][w] = dp[i - 1][w]
    return dp


def reconstruct_knapsack_items(
    dp: list[list[int]], items: list[tuple[int, int]], capacity: int
) -> tuple[int, list[int]]:
    n = len(items)
    chosen_items = []
    w = capacity

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen_items.append(i)
            weight, _ = items[i - 1]
            w -= weight

    chosen_items.reverse()
    return dp[n][capacity], chosen_items


def print_dp_table(dp: list[list[int]]) -> None:
    for row in dp:
        print(*row)


def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        func(*args, **kwargs)
        result = time.perf_counter() - start
        return result
    return wrapper


def compare_times(items: list[tuple[int, int]], capacity: int) -> None:
    """
    Орієнтовне порівняння часу виконання (не строгий бенчмарк):
    замір проводиться за один прогін без прогріву та без урахування
    накладних витрат інтерпретатора Python
    """
    print(f"dp: {timer(backpack_dp)(items, capacity)}")
    print(f"bruteforce: {timer(backpack_bruteforce)(items, capacity)}")

random_items = [(random.randint(1, 15), random.randint(10, 100)) for _ in range(20)]

# weight value
items = [(5,10), (4,40), (6,30), (3,50), (2,15)]

dp = backpack_dp(items, 10)
print_dp_table(dp)

dp_value, dp_items = reconstruct_knapsack_items(dp, items, 10)
bf_value, bf_items = backpack_bruteforce(items, 10)

print(f"bruteforce: value={bf_value}, items={bf_items}")
print(f"dp: value={dp_value}, items={dp_items}")

assert dp_value == bf_value and dp_items == bf_items

compare_times(random_items, 50)
