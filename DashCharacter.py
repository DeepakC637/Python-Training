def dash_join(s):
    if not s:
        return ""
    result = s[0]
    for ch in s[1:]:
        result += "-" + ch
    return result
print(dash_join("abc"))    
print(dash_join("python"))  
print(dash_join("a"))       