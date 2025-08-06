"""
Had we implemented the scale function (page 25) as follows, does it work properly? 
Explain why or why not.
"""
def scale(data, factor):
    for val in data:
        val *= factor

e = [12, 3, 4, 5]
lmao = scale(e, 2)
print(e)
