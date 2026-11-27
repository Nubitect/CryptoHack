from Crypto.Util.number import *
import base64

# Easy way
start = 11515195063862318899931685488813747395775516287289682636499965282714637259206269

message = long_to_bytes(start).decode()

print(message)

# Interesting way
hex_num = hex(start)

byte = bytes.fromhex(hex_num[2:]).decode()

print(byte)
