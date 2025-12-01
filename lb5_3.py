import string

text = "Python is readable and expressive."
#Перетворення у нижній регістр і видалення пунктуації
text = text.lower().translate(str.maketrans('', '', string.punctuation))

#Список слів
words = text.split()
print("Список слів:", words)

#Множина унікальних слів
unique = set(words)
print("Унікальні слова:", unique)

#Кортеж відсортованих слів за довжиною
sorted_tuple = tuple(sorted(words, key=len))
print("Кортеж за довжиною:", sorted_tuple)

#Словник частот
freq = {word: words.count(word) for word in words}
print("Частоти:", freq)

#Статистика
print("Загальна кількість:", len(words))
print("Кількість унікальних:", len(unique))
print("Топ-5 найчастіших:", sorted(freq.items(), key=lambda x: x[1], reverse=True)[:5])