from queue import Queue
import time
import random


# Черга заявок
requests_queue = Queue()
request_id = 1


def generate_request():
    """Генерує нову заявку та додає в чергу"""
    global request_id
    request = f"Request-{request_id}"
    print(f"[+] Створено заявку: {request}")
    requests_queue.put(request)
    request_id += 1


def process_request():
    """Обробляє заявку з черги"""
    if not requests_queue.empty():
        request = requests_queue.get()
        print(f"[✔] Оброблено: {request}")
    else:
        print("[!] Черга порожня, немає що обробляти.")


def main():
    print("Система обробки заявок запущена. Натисніть Ctrl+C для виходу.\n")

    try:
        while True:
            generate_request()
            time.sleep(0.5)

            process_request()
            time.sleep(0.5)

    except KeyboardInterrupt:
        print("\nЗавершення роботи...")


if __name__ == "__main__":
    main()
