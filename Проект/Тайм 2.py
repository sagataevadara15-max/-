all_tasks = []
def add_new_task():
    print("")
    print("---------------------------------")
    print("--- Добавление новой задачи ---")
    print("---------------------------------")
    title = input("Введите название задачи: ")
    if title == "":
        print("Ошибка: Название не может быть пустым!")
        return
    category = input("Введите категорию (Работа, Отдых, Домашние дела, Учеба, Хобби): ")
    if category == "":
        category = "Общее"
    time_planned = input("Планируемое время (от 1 минуты до 10 часов): ")
    if time_planned == "":
        time_planned = "Не указано"
    new_id = len(all_tasks) + 1
    task = {
        "id": new_id,
        "title": title,
        "category": category,
        "time_planned": time_planned,
        "status": "В процессе"
    }
    all_tasks.append(task)
    print("Ура! Задача успешно добавлена.")
def show_all_tasks():
    print("")
    print("--- Список всех задач ---")
    if len(all_tasks) == 0:
        print("Тут пока ничего нет. Список пуст.")
        return
    for task in all_tasks:
        print("ID: " + str(task["id"]) + " | [" + task["status"] + "] " + task["title"])
        print("Категория: " + task["category"] + " | Время: " + task["time_planned"])
        print("------------------------------")
def update_task_status():
    show_all_tasks()
    if len(all_tasks) == 0:
        return
    selected_id = input("Введите ID задачи, чтобы изменить статус: ")
    if not selected_id.isdigit():
        print("Нужно ввести именно число!")
        return
    selected_id = int(selected_id)
    for task in all_tasks:
        if task["id"] == selected_id:
            print("1. В процессе")
            print("2. Завершена")
            user_choice = input("Выберите новый статус (1 или 2): ")
            if user_choice == "1":
                task["status"] = "В процессе"
            elif user_choice == "2":
                task["status"] = "Завершена"
            else:
                print("Вы ввели что-то не то!")
                return
            print("Статус успешно изменен!")
            return
    print("Задачи с таким ID нет в списке.")
def delete_task_by_id():
    show_all_tasks()
    if len(all_tasks) == 0:
        return
    selected_id = input("Введите ID задачи для удаления: ")
    if not selected_id.isdigit():
        print("Нужно число!")
        return
    selected_id = int(selected_id)
    for task in all_tasks:
        if task["id"] == selected_id:
            all_tasks.remove(task)
            counter = 1
            for t in all_tasks:
                t["id"] = counter
                counter = counter + 1
            print("Задача удалена из списка.")
            return
    print("Не нашли задачу с таким ID.")
while True:
    print("")
    print("===== TIME MANAGEMENT KEEPER =====")
    print("1. Посмотреть все задачи")
    print("2. Добавить новую задачу")
    print("3. Изменить статус задачи")
    print("4. Удалить задачу")
    print("5. Выйти из приложения")
    print("==================================")
    menu_choice = input("Выберите действие (1-5): ")
    if menu_choice == "1":
        show_all_tasks()
    elif menu_choice == "2":
        add_new_task()
    elif menu_choice == "3":
        update_task_status()
    elif menu_choice == "4":
        delete_task_by_id()
    elif menu_choice == "5":
        print("Программа закрыта")
        break
    else:
        print("Кажется, вы ошиблись кнопкой. Попробуйте от 1 до 5.")
