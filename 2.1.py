import time
import tracemalloc


def get_product_links():
    return [f"https://example.com/product/{i}" for i in range(50)]


def parse_product_details(link):
    # Имитация сетевого запроса
    time.sleep(0.05)
    return {
        "url": link,
        "product": link,
        "data": "details"
    }


def get_product_data_concurrently():
    start_time = time.time()
    tracemalloc.start()

    # Точь-в-точь как в задании
    products = get_product_links()  # 50 ссылок
    details = []

    for link in products:
        details.append(parse_product_details(link))

    end_time = time.time()
    current_memory, peak_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    current_memory_mb = current_memory / (1024 * 1024)
    peak_memory_mb = peak_memory / (1024 * 1024)

    print(f"Спарсено {len(details)} продуктов")
    print(f"\nВремя обработки: {end_time - start_time:.4f} секунд")
    print(f"Использование памяти (текущее): {current_memory_mb:.2f} MB")
    print(f"Использование памяти (пиковое): {peak_memory_mb:.2f} MB")


# Запуск основной функции
if __name__ == "__main__":
    get_product_data_concurrently()