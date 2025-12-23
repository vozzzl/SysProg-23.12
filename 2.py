import concurrent.futures
from concurrent.futures import ThreadPoolExecutor
import time
import tracemalloc


def get_product_data_concurrently():
    def get_product_links():
        return [f"https://example.com/product/{i}" for i in range(50)]

    def parse_product_details(link):
        # Имитация сетевого запроса
        time.sleep(0.05)
        return {
            "url": link
        }

    start_time = time.time()
    tracemalloc.start()
    # Используем ThreadPoolExecutor с 4 потоками
    with ThreadPoolExecutor(max_workers=4) as executor:
        products = get_product_links()
        # Запускаем все задачи параллельно
        future_to_url = {
            executor.submit(parse_product_details, link): link
            for link in products
        }
        details = []
        for future in concurrent.futures.as_completed(future_to_url):
            try:
                result = future.result()
                details.append(result)
            except Exception as e:
                print(f"Ошибка при обработке: {e}")

    # ПЕРЕМЕЩАЕМ ВСЕ ИЗМЕРЕНИЯ СЮДА, ВНУТРЬ ФУНКЦИИ
    end_time = time.time()
    current_memory, peak_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    current_memory_mb = current_memory / (1024 * 1024)
    peak_memory_mb = peak_memory / (1024 * 1024)

    # ВОЗВРАЩАЕМ НЕ ТОЛЬКО details, НО И РЕЗУЛЬТАТЫ ИЗМЕРЕНИЙ
    return details, end_time - start_time, current_memory_mb, peak_memory_mb


# Вызываем функцию и получаем все результаты
details, elapsed_time, current_memory_mb, peak_memory_mb = get_product_data_concurrently()

print(details)
print(f"\nВремя обработки: {elapsed_time:.4f} секунд")
print(f"Использование памяти (текущее): {current_memory_mb:.2f} MB")
print(f"Использование памяти (пиковое): {peak_memory_mb:.2f} MB")