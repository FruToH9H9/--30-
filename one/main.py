from numba import njit
import time 
import matplotlib.pyplot as plt 
import numpy as np 

@njit
def cocktail_sort(arr):
    n = len(arr)
    left = 0
    right = n - 1
    swapped = True
    while swapped:
        swapped = False
        for i in range(left, right):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        if not swapped:
            break
        
        right -= 1
        swapped = False
        
        for i in range(right, left, -1):
            if arr[i] < arr[i - 1]:
                arr[i], arr[i - 1] = arr[i - 1], arr[i]
                swapped = True
                
        left += 1 

M_values = [1000, 2000, 4000, 8000, 16000, 32000, 64000, 128000]
best_times = []
avg_times = []
worst_times = []

for M in M_values:
    times = []

    for series in range(8):
        for run in range(20):
            arr = np.random.uniform(-1, 1, M)
            start = time.perf_counter()
            cocktail_sort(arr)
            end = time.perf_counter()
            times.append(end - start)

    best_times.append(min(times))
    worst_times.append(max(times))
    avg_times.append(sum(times) / len(times))

    print(f"M={M}: best={best_times[-1]:.4f}, " 
          f"avg={avg_times[-1]:.4f}, " 
          f"worst={worst_times[-1]:.4f}")

plt.figure(figsize=(10, 6))
plt.plot(M_values, best_times, marker='o', label='Best')
plt.plot(M_values, avg_times, marker='o', label='Average')
plt.plot(M_values, worst_times, marker='o', label='Worst')
plt.xlabel("Размер массива (M)") 
plt.ylabel("Время (секунды)")
plt.title("Сортировка перемешиванием: зависимость времени от размера массива")
plt.legend()
plt.grid(True) 
plt.show()