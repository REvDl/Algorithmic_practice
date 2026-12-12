


class MaxHeap:
    def __init__(self):
        self.heap = []

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self.heap[index] > self.heap[parent]:
                self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
                index = parent
            else:
                break

    def _sift_down(self, index):
        n = len(self.heap)
        while (2 * index + 1) < n:
            left = 2 * index + 1
            right = 2 * index + 2
            if right < n:
                if self.heap[right] > self.heap[left]:
                    target = right
                else:
                    target = left
            else:
                target = left
            if self.heap[index] < self.heap[target]:
                self.heap[index], self.heap[target] = self.heap[target], self.heap[index]
                index = target
            else:
                break

    def insert(self, val):
        self.heap.append(val)
        self._sift_up(len(self.heap) - 1)

    def extract_max(self):
        if not self.heap:
            return None
        elif len(self.heap) == 1:
            return self.heap.pop()
        max_val = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sift_down(0)
        return max_val


max_heap = MaxHeap()

nums = [9,10,8,5,3,7,6,1,2,4]

def test_max_heap(nums: list[int]):
    for num in nums:
        max_heap.insert(num)
    print(max_heap.heap)
    for _ in range(len(nums)):
        print(max_heap.extract_max())
    print(max_heap.heap)

test_max_heap(nums)


class PriorityHeap(MaxHeap):
    def add_task(self, name: str, priority: int):
        super().insert((priority, name))

    def execute_next(self):
        task = super().extract_max()
        if not task:
            return None
        priority, name = task
        print(f"task name: {name}, priority: {priority}")
        return task


tasks = ["Виправити критичний баг", "Написати документацію", "Полити квіти", "Зробити бекап БД", "Відповісти на листи"]
priorities = [10, 3, 1, 9, 5]


def test_priority_heap(tasks: list[str], priorities: list[int]):
    if len(tasks) != len(priorities):
        print("Помилка: кількість задач і пріоритетів не збігається.")
        return

    pq = PriorityHeap()
    for name, priority in zip(tasks, priorities):
        pq.add_task(name, priority)
    print(pq.heap)
    for _ in range(len(tasks)):
        pq.execute_next()


test_priority_heap(tasks, priorities)

# hard lvl
import time
from functools import wraps
import random

def generate_array(size: int) -> list[int]:
    return [random.randint(0, 1_000_000) for _ in range(size)]

def timer(func):
	@wraps(func)
	def wrapper(*args, **kwargs):
		start = time.perf_counter()
		func(*args, **kwargs)
		result = time.perf_counter() - start
		return result
	return wrapper

def heap_sort(arr):
    def _sift_down(arr, n, index):
        while (2 * index + 1) < n:
            left = 2 * index + 1
            right = 2 * index + 2
            if right < n:
                if arr[right] > arr[left]:
                    target = right
                else:
                    target = left
            else:
                target = left
            if arr[index] < arr[target]:
                arr[index], arr[target] = arr[target], arr[index]
                index = target
            else:
                break
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(arr, n, i)

    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        _sift_down(arr, i, 0)
    return arr

arr = [10, 1, 0, 2, 3, 4, 11, 23, -5, 16]
print(heap_sort(arr))

def compare_sort_times(arr):
    """
    Орієнтовне порівняння часу виконання (не строгий бенчмарк):
    замір проводиться за один прогін без прогріву та без урахування
    накладних витрат інтерпретатора Python проти C-реалізації Timsort.
    """
    print(f"heap sort: {timer(heap_sort)(arr.copy())}")
    print(f"sort: {timer(sorted)(arr.copy())}")



arrays_for_compare = [generate_array(100_000), generate_array(1_000_000)]
for array in arrays_for_compare:
    compare_sort_times(array)
