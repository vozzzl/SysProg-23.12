from concurrent.futures import ThreadPoolExecutor, as_completed
import time
import tracemalloc
def resize_image(img_path):
    return f"processed_{img_path}"
images = [f'img{i}.jpg' for i in range(1, 16)]
processed = []

start_time = time.time()
tracemalloc.start()

with ThreadPoolExecutor(max_workers=5) as executor:
    future_to_image = {executor.submit(resize_image, img): img for img in images}

    for future in as_completed(future_to_image):
        processed.append(future.result())

current_memory, peak_memory = tracemalloc.get_traced_memory()
tracemalloc.stop()
current_memory_mb = current_memory / (1024 * 1024)
peak_memory_mb = peak_memory / (1024 * 1024)

print(f"обработано изображений {len(processed)}")
print(f"время выполнения: {time.time() - start_time:}")
print(f"Использование памяти (текущее): {current_memory_mb:.2f} MB")
print(f"Использование памяти (пиковое): {peak_memory_mb:.2f} MB")