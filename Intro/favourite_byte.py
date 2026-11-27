ciphertext = bytes.fromhex("0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104")
know_text = b'crypto{'

partial_key = bytes([c ^ p for c, p in zip(ciphertext, know_text)])
print(partial_key)

key = b'myXORkey'
flag = bytes(c ^ key[i % len(key)] for i, c in enumerate(ciphertext)) #enumerate() hands pair of index and value, and provides a counter
print(flag)

# def xor(a, b):
#     if isinstance(b, int):
#         b = bytes([b])
#     return bytes(a[i] ^ b[i % len(b)] for i in range(len(a)))
#
# for k in range(256):
#     result = xor(data, k)
#     if result.startswith(b"crypto{"):
#         print(k, result)
