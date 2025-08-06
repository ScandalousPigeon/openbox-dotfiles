def numberer():
    ask = input("Please enter the text:\n >")
    temp = [block for block in ask.split("\n") if block]
    for i in range(len(temp)):
        temp[i] = str(i + 1) + " " + temp[i]
    return "\n".join(temp)

hello = numberer()
print(hello)