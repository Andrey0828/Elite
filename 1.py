def f1(s):
    m = []
    d = {')': '(', '}': '{', ']': '['}

    for char in s:
        if char in d.values():
            m.append(char)
        elif char in d:
            if not m or m.pop() != d[char]:
                return False
    return not m


print(f1(input("Введите строку: ")))
