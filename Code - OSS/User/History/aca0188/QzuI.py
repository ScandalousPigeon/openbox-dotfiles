def norm(v, p=2):
    return sum([i ** p for i in v]) ** (1 / p)

norm2 = norm((4, 3), 5)

print(norm2)