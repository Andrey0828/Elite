def anagram(s, t):
    if len(s) != len(t):
        return False

    char_count = [0] * 26

    for char in s:
        char_count[ord(char) - ord('a')] += 1

    for char in t:
        index = ord(char) - ord('a')
        char_count[index] -= 1
        if char_count[index] < 0:
            return False

    return True


s = input("Введите первую строку: ").strip()
t = input("Введите вторую строку: ").strip()
print(anagram(s, t))
