hidden = "!xNqUzFk wSvIj pEyDbOmCg"
message = hidden
code = message[14:24]
code1 = code[::-1]
code2 = code1[::1]
print(code2)
print(len(message)//2)
