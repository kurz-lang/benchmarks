# Packs 2 MB with LZ77: a part that was there before becomes its distance and length. Then unpacks it.
SIZE = 2000000
seed = 11


def next_random(limit):
    global seed
    seed = seed * 16807 % 2147483647
    return seed % limit


def made():
    words = [bytes(97 + next_random(26) for _ in range(2 + next_random(8))) for _ in range(500)]
    data = bytearray()
    while len(data) < SIZE:
        data += words[next_random(500)]
        data.append(32)
    return bytes(data[:SIZE])


# A bit in front of each group of 8 parts tells whether it is a byte, or two bytes of distance and one of length.
def pack(data):
    last = [-1] * 32768
    out = bytearray()
    flags = parts = i = 0
    size = len(data)
    while i < size:
        if parts % 8 == 0:
            flags = len(out)
            out.append(0)
        length = 0
        if i + 3 <= size:
            place = ((data[i] | data[i + 1] << 8 | data[i + 2] << 16) * 506832829 & 0xFFFFFFFF) >> 17
            before = last[place]
            last[place] = i
            if before >= 0 and i - before < 65536:
                most = min(255, size - i)
                while length < most and data[before + length] == data[i + length]:
                    length += 1
        if length >= 4:
            out[flags] |= 1 << parts % 8
            out += (i - before).to_bytes(2, "little")
            out.append(length)
            i += length
        else:
            out.append(data[i])
            i += 1
        parts += 1
    return out


def unpack(packed):
    out = bytearray()
    i = 0
    while i < len(packed):
        flags = packed[i]
        i += 1
        for bit in range(8):
            if i >= len(packed):
                break
            if flags >> bit & 1:
                start = len(out) - (packed[i] | packed[i + 1] << 8)
                for j in range(start, start + packed[i + 2]):
                    out.append(out[j])
                i += 3
            else:
                out.append(packed[i])
                i += 1
    return out


def main():
    data = made()
    for _ in range(5):
        packed = pack(data)
        back = unpack(packed)
        assert len(back) == SIZE
    checksum = 0
    for x in packed:
        checksum = (checksum * 31 + x) % 1000000007
    print(len(data), "bytes became", len(packed), "check", checksum, str(back == data).lower())


main()
