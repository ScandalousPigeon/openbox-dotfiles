def norm(v, p=2):
    return sum([i ** p for i in v]) ** (1 / p)

2norm = norm((4, 3))