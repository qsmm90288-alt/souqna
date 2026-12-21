import struct, zlib
def ch(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t+d)&0xffffffff)
def make(path, size):
raw = (b"\x00" + b"\x1b\x5e\x20" * size) * size
data = b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw)) + ch(b"IEND", b"")
open(path, "wb").write(data)
make("icon-192.png", 192)
make("icon-512.png", 512)
print("DONE")
