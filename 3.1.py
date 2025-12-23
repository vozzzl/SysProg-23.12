import numpy as np
import tracemalloc
import time

def calc_det(m):
    return np.linalg.det(m)

start_time = time.time()
tracemalloc.start()

matrices = [np.random.rand(30, 30) for _ in range(6)]
results = []
for matrix in matrices:
    results.append(calc_det(matrix))

end_time = time.time()
current_memory, peak_memory = tracemalloc.get_traced_memory()
tracemalloc.stop()
current_memory_mb = current_memory / (1024 * 1024)
peak_memory_mb = peak_memory / (1024 * 1024)

print(results)
print(f"\nВремя обработки: {end_time - start_time:.4f} секунд")
print(f"Использование памяти (текущее): {current_memory_mb:.2f} MB")
print(f"Использование памяти (пиковое): {peak_memory_mb:.2f} MB")