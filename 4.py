import time
import tracemalloc
from concurrent.futures import ProcessPoolExecutor
import os
def create_test_files():
    for i in range(1, 8):
        with open(f'file{i}.txt', 'w') as f:
            f.write('A' * i * 10)

def encrypt_file(name):
    with open(name, 'rb') as f:
        data = f.read()
    encrypted = bytes([b ^ ord('k') for b in data])
    new_name = name + '.enc'
    with open(new_name, 'wb') as f:
        f.write(encrypted)
    return new_name

if __name__ == '__main__':
    create_test_files()

    tracemalloc.start()
    start_time = time.time()

    files = [f'file{i}.txt' for i in range(1, 8)]

    with ProcessPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(encrypt_file, files))

    end_time = time.time()

    current_memory, peak_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    current_memory_mb = current_memory / (1024 * 1024)
    peak_memory_mb = peak_memory / (1024 * 1024)

    print("Зашифрованные файлы:", results)
    print(f"\nВремя обработки: {end_time - start_time:.4f} секунд")
    print(f"Использование памяти (текущее): {current_memory_mb:.2f} MB")
    print(f"Использование памяти (пиковое): {peak_memory_mb:.2f} MB")