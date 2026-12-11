def first_and_last(s):
    if not s:
        return ""
    return s[0] + s[-1]

print(first_and_last("python"))  
print(first_and_last("a"))       