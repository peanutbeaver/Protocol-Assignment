import sys
import struct

formats = ['i f ?', '? c 9s', '9s f i', '? i c']

for i in range(4):
    unpacker = struct.Struct(formats[i])
    with open(sys.argv[i + 1], 'rb') as f:
        data = f.read(unpacker.size)
        print(unpacker.unpack(data))

values = [
    ('11s i ?', (b'elso', 89, True)),
    ('f ? c', (92.5, False, b'X')),
    ('i 9s f', (80, b'masodik', 99.9)),
    ('c i 12s', (b'Z', 111, b'harmadik'))
]

for fmt, vals in values:
    packer = struct.Struct(fmt)
    print(packer.pack(*vals))