code = input().strip()
if len(code) == 8 and code.startswith("LIB") and code[3:].isdigit():
    print("Valid")
else:
    print("Invalid")
