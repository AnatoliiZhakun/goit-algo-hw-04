import random
import timeit


# ---------- Алгоритм сортування вставками ----------
def insertion_sort(arr):
    a = arr.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and key < a[j]:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


# ---------- Алгоритм сортування злиттям ----------
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ---------- Тестування ----------
def benchmark():
    sizes = [1000, 5000, 10000, 20000]  # різні розміри масивів
    results = {}

    for n in sizes:
        data = [random.randint(0, 100000) for _ in range(n)]

        # вимір часу для кожного алгоритму
        t_insertion = timeit.timeit(lambda: insertion_sort(data), number=1)
        t_merge = timeit.timeit(lambda: merge_sort(data), number=1)
        t_timsort = timeit.timeit(lambda: sorted(data), number=1)

        results[n] = {
            "Insertion Sort": t_insertion,
            "Merge Sort": t_merge,
            "Timsort (Python)": t_timsort,
        }

    return results


if __name__ == "__main__":
    results = benchmark()
    for n, times in results.items():
        print(f"\nРозмір масиву: {n}")
        for algo, t in times.items():
            print(f"{algo:20s}: {t:.6f} сек")
