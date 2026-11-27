string = "label"

code = list(string.encode('ascii'))

# simple
key = 13
xored = [c ^ key for c in code]
print(xored)

result=bytes(xored).decode('ascii')
print(result)

# fun way
bits = [format(c, '08b') for c in code]

new_bits = []

for bit in bits:
    bit = int(bit, 2)
    comparison = bit ^ 13
    new_bits.append(format(comparison, '08b'))

print(new_bits)

new_string = ''

for bit in new_bits:
    bit = int(bit, 2)
    new_string += chr(bit)

print(new_string)


