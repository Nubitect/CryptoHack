KEY1 = "a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313"
KEY1_xor_KEY2 = "37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e"
KEY2_xor_KEY3 = "c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1"
FLAG_xor_keys = "04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf"

def xor(a, b):
    return bytes(x ^ y for x, y in zip(a, b)) #equal to retun bytes(a[i] ^ b[i] for i in range(len(a)))

A = bytes.fromhex(KEY1)
KEY1_xor_KEY2 = bytes.fromhex(KEY1_xor_KEY2)
KEY2_xor_KEY3 = bytes.fromhex(KEY2_xor_KEY3)
FLAG_xor_keys = bytes.fromhex(FLAG_xor_keys)

B = xor(KEY1_xor_KEY2, A)

C = xor(B, KEY2_xor_KEY3)

FLAG = xor(xor(xor(A, B), C), FLAG_xor_keys)

print(FLAG)
