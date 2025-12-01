nums = [7, 14, 21, 14, 7]
print("Початковий список:", nums)

# 1. Видалити дублікати зі збереженням порядку
unique = []
for n in nums:
    if n not in unique:
        unique.append(n)
print("Без дублікатів:", unique)

# 2. Множина парних чисел
evens = {n for n in nums if n % 2 == 0}
print("Парні:", evens)

# 3. Кортеж перших п’яти мінімальних чисел
tuple_min5 = tuple(sorted(nums)[:5])
print("Перші 5 мінімальних:", tuple_min5)

# 4. Словник позиція → значення
d = {i: nums[i] for i in range(len(nums))}
print("Словник позицій:", d)

# 5. Статистика
print("Кількість елементів:", len(nums))
print("Мінімум:", min(nums))
print("Максимум:", max(nums))
print("Дублікати:", [x for x in nums if nums.count(x) > 1])