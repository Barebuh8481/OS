import multiprocessing
import time
import random

# Функция управления инвентарем
def manage_inventory(worker_name, inventory, lock):
    for _ in range(10):  # Каждый работник выполняет 10 операций, _ как заглушка
        action = random.choice(["add", "take"])  # Случайно выбираем действие
        if action == "add":
            quantity = random.randint(20, 50)  # Случайное количество для добавления
        else:
            quantity = random.randint(10, 30)  # Случайное количество для забора

        lock.acquire()  # Захватываем замок
        try:
            if action == "add":  # Работник добавляет товар
                inventory.value += quantity
                print(f"{worker_name} добавил {quantity} товаров. В кладовке: {inventory.value}")
            elif action == "take":  # Работник забирает товар
                if inventory.value >= quantity:  # Проверяем, достаточно ли товаров
                    inventory.value -= quantity
                    print(f"{worker_name} забрал {quantity} товаров. В кладовке: {inventory.value}")
                else:
                    print(f"{worker_name}: недостаточно товаров в кладовке. В кладовке: {inventory.value}")
        finally:
            lock.release()  # Гарантированное освобождение замка

        time.sleep(0.1)  # Задержка между операциями

# Основная часть программы
if __name__ == "__main__":
    # Начальное количество товаров на складе
    initial_inventory = 5000

    # Создаем объект Value для общего доступа к инвентарю
    inventory = multiprocessing.Value('i', initial_inventory)

    # Создаем объект Lock для синхронизации доступа к инвентарю
    lock = multiprocessing.Lock()

    # Количество работников
    num_workers = 1000

    # Создаем процессы для каждого работника
    processes = []
    for i in range(num_workers):
        worker_name = f"Работник {i + 1}"
        process = multiprocessing.Process(target=manage_inventory, args=(worker_name, inventory, lock))
        processes.append(process)

    # Запускаем процессы
    for process in processes:
        process.start()

    # Ждем завершения всех процессов
    for process in processes:
        process.join()

    # Выводим итоговое количество товаров на складе
    print(f"Итоговое количество товаров на складе: {inventory.value}")