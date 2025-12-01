A = {1, 2, 3}
B = {3, 4, 5}

print("A ∪ B =", A.union(B))
print("A ∩ B =", A.intersection(B))
print("A - B =", A.difference(B))
print("A Δ B =", A.symmetric_difference(B))

# Через оператори
print("Через оператори:", A | B, A & B, A - B, A ^ B)

# Перетворення
print("A як список:", list(A))
