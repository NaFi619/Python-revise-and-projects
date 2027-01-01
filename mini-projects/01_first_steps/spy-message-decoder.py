hidden = "!xNqUzFk wSvIj pEyDbOmCg"

decodeing = hidden[::2]
message = decodeing[::-1]
print(message)

size = len(message)
print(size)
