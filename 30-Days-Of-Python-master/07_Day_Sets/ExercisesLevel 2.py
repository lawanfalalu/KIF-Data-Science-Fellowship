A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}

# 1. Join (union) A and B
print(A | B)

# 2. Intersection
print(A & B)

# 3. Is A a subset of B?
print(A.issubset(B))  # True

# 4. Are they disjoint?
print(A.isdisjoint(B))  # False

# 5. Join in both orders; both unions are equal
print(A | B)
print(B | A)

# 6. Symmetric difference
print(A ^ B)  # {27, 28}

# 7. Delete the sets
del A, B