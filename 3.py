import numpy as np
from concurrent.futures import ProcessPoolExecutor
import tracemalloc
import time
def calc_det(m):
    return np.linalg.det(m)
start_time = time.time()
tracemalloc.start()

if __name__ == "__main__":
    matrices = [np.random.rand(30, 30) for _ in range(6)]
    with ProcessPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(calc_det, matrices))
        end_time = time.time()
        current_memory, peak_memory = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        current_memory_mb = current_memory / (1024 * 1024)
        peak_memory_mb = peak_memory / (1024 * 1024)

    print(results)
    print(f"\nВремя обработки: {end_time - start_time:.4f} секунд")
    print(f"Использование памяти (текущее): {current_memory_mb:.2f} MB")
    print(f"Использование памяти (пиковое): {peak_memory_mb:.2f} MB")