import time
import tracemalloc

def resize_image(image_path):
    return f"Обработано: {image_path}"

images = ['img1.jpg', 'img2.jpg', 'img3.jpg', 'img4.jpg', 'img5.jpg']
processed = []
start_time = time.time()
tracemalloc.start()

for img_path in images:
    result = resize_image(img_path)
    processed.append(result)
end_time = time.time()
current_memory, peak_memory = tracemalloc.get_traced_memory()
tracemalloc.stop()
current_memory_mb = current_memory / (1024 * 1024)
peak_memory_mb = peak_memory / (1024 * 1024)
print("Обработанные изображения:")
for item in processed:
    print(item)

print(f"\nВремя обработки: {end_time - start_time:.4f} секунд")
print(f"Использование памяти (текущее): {current_memory_mb:.2f} MB")
print(f"Использование памяти (пиковое): {peak_memory_mb:.2f} MB")