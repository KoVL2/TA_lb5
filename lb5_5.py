subjects = {
    "Math": 20,
    "Python": 28,
    "Physics": 16,
    "Algorithms": 18,
    "English": 14
}

#Перетворення значень у список
hours_list = list(subjects.values())

#Загальна кількість годин
total = sum(hours_list)

#Пошук предмета з максимальною кількістю годин
max_hour = max(hours_list)
#знайти ключ за значенням
subject_max = [subj for subj, h in subjects.items() if h == max_hour][0]

#Перетворення для демонстрації
hours_set = set(hours_list)
hours_tuple = tuple(hours_list)

print("Словник предметів:", subjects)
print("Список годин:", hours_list)
print("Множина годин:", hours_set)
print("Кортеж годин:", hours_tuple)
print("Загальна кількість годин:", total)
print("Предмет з найбільшою кількістю годин:", subject_max)
