"""Tiny QR Code encoder: byte mode, error correction level M, versions 1-10.

Written for the demo so the labels need no third-party QR package.
Structure follows ISO/IEC 18004; it is not a full implementation.
"""
# Level M tables, index = version (1..10)
ECC_PER_BLOCK = [0, 10, 16, 26, 18, 24, 16, 18, 22, 22, 26]
NUM_BLOCKS = [0, 1, 1, 1, 2, 2, 4, 4, 4, 5, 5]


def raw_modules(ver):
    n = (16 * ver + 128) * ver + 64
    if ver >= 2:
        k = ver // 7 + 2
        n -= (25 * k - 10) * k - 55
        if ver >= 7:
            n -= 36
    return n


def data_codewords(ver):
    return raw_modules(ver) // 8 - ECC_PER_BLOCK[ver] * NUM_BLOCKS[ver]


def gf_mul(x, y):
    z = 0
    for i in range(7, -1, -1):
        z = (z << 1) ^ ((z >> 7) * 0x11D)
        z ^= ((y >> i) & 1) * x
    return z


def rs_divisor(deg):
    result = [0] * (deg - 1) + [1]
    root = 1
    for _ in range(deg):
        for j in range(deg):
            result[j] = gf_mul(result[j], root)
            if j + 1 < deg:
                result[j] ^= result[j + 1]
        root = gf_mul(root, 2)
    return result


def rs_remainder(data, divisor):
    result = [0] * len(divisor)
    for b in data:
        factor = b ^ result.pop(0)
        result.append(0)
        for i, c in enumerate(divisor):
            result[i] ^= gf_mul(c, factor)
    return result


def make_codewords(payload, ver):
    """Byte-mode bit stream, padded, split in blocks, ECC added."""
    bits = "0100" + format(len(payload), "08b" if ver < 10 else "016b")
    bits += "".join(format(b, "08b") for b in payload)
    cap = data_codewords(ver) * 8
    bits += "0" * min(4, cap - len(bits))
    bits += "0" * (-len(bits) % 8)
    data = [int(bits[i:i + 8], 2) for i in range(0, len(bits), 8)]
    pad = 0xEC
    while len(data) < cap // 8:
        data.append(pad)
        pad ^= 0xEC ^ 0x11
    nblk, ecc_len = NUM_BLOCKS[ver], ECC_PER_BLOCK[ver]
    raw = raw_modules(ver) // 8
    n_short = nblk - raw % nblk
    short_len = raw // nblk
    div = rs_divisor(ecc_len)
    blocks, k = [], 0
    for i in range(nblk):
        n = short_len - ecc_len + (0 if i < n_short else 1)
        dat = data[k:k + n]
        k += n
        ecc = rs_remainder(dat, div)
        if i < n_short:
            dat = dat + [0]
        blocks.append(dat + ecc)
    out = []
    for i in range(len(blocks[0])):
        for j, blk in enumerate(blocks):
            if i != short_len - ecc_len or j >= n_short:
                out.append(blk[i])
    return out


def align_positions(ver):
    if ver == 1:
        return []
    n = ver // 7 + 2
    step = (ver * 4 + n * 2 + 1) // (n * 2 - 2) * 2
    result, pos = [6], ver * 4 + 10
    for _ in range(n - 1):
        result.insert(1, pos)
        pos -= step
    return result


def function_map(ver):
    """Return (modules, is_function) with finder/timing/alignment drawn."""
    size = ver * 4 + 17
    mod = [[False] * size for _ in range(size)]
    fn = [[False] * size for _ in range(size)]

    def put(x, y, dark):
        mod[y][x] = dark
        fn[y][x] = True

    for i in range(size):
        put(6, i, i % 2 == 0)
        put(i, 6, i % 2 == 0)
    for cx, cy in ((3, 3), (size - 4, 3), (3, size - 4)):
        for dy in range(-4, 5):
            for dx in range(-4, 5):
                x, y = cx + dx, cy + dy
                if 0 <= x < size and 0 <= y < size:
                    put(x, y, max(abs(dx), abs(dy)) not in (2, 4))
    pos = align_positions(ver)
    for i, cx in enumerate(pos):
        for j, cy in enumerate(pos):
            if (i, j) in ((0, 0), (0, len(pos) - 1), (len(pos) - 1, 0)):
                continue
            for dy in range(-2, 3):
                for dx in range(-2, 3):
                    put(cx + dx, cy + dy, max(abs(dx), abs(dy)) != 1)
    put_format(mod, fn, size, 0)
    if ver >= 7:
        rem = ver
        for _ in range(12):
            rem = (rem << 1) ^ ((rem >> 11) * 0x1F25)
        bits = ver << 12 | rem
        for i in range(18):
            a, b = size - 11 + i % 3, i // 3
            put(a, b, bool((bits >> i) & 1))
            put(b, a, bool((bits >> i) & 1))
    return mod, fn


def put_format(mod, fn, size, mask):
    rem = mask  # level M has format code 0b00
    for _ in range(10):
        rem = (rem << 1) ^ ((rem >> 9) * 0x537)
    bits = (mask << 10 | rem) ^ 0x5412

    def put(x, y, dark):
        mod[y][x] = dark
        fn[y][x] = True

    bit = lambda i: bool((bits >> i) & 1)  # noqa: E731
    for i in range(6):
        put(8, i, bit(i))
    put(8, 7, bit(6))
    put(8, 8, bit(7))
    put(7, 8, bit(8))
    for i in range(9, 15):
        put(14 - i, 8, bit(i))
    for i in range(8):
        put(size - 1 - i, 8, bit(i))
    for i in range(8, 15):
        put(8, size - 15 + i, bit(i))
    put(8, size - 8, True)


def data_order(size, fn):
    """Yield (x, y) of data modules in the standard zig-zag order."""
    for right in range(size - 1, 0, -2):
        if right <= 6:
            right -= 1
        upward = ((right + 1) & 2) == 0
        for vert in range(size):
            y = size - 1 - vert if upward else vert
            for x in (right, right - 1):
                if not fn[y][x]:
                    yield x, y


MASKS = [
    lambda x, y: (x + y) % 2 == 0,
    lambda x, y: y % 2 == 0,
    lambda x, y: x % 3 == 0,
    lambda x, y: (x + y) % 3 == 0,
    lambda x, y: (x // 3 + y // 2) % 2 == 0,
    lambda x, y: x * y % 2 + x * y % 3 == 0,
    lambda x, y: (x * y % 2 + x * y % 3) % 2 == 0,
    lambda x, y: ((x + y) % 2 + x * y % 3) % 2 == 0,
]


def penalty(mod):
    """Simplified score: long runs, 2x2 blocks and dark/light balance."""
    size = len(mod)
    score = 0
    for grid in (mod, [list(c) for c in zip(*mod)]):
        for row in grid:
            run = 1
            for a, b in zip(row, row[1:]):
                run = run + 1 if a == b else 1
                if run == 5:
                    score += 3
                elif run > 5:
                    score += 1
    for y in range(size - 1):
        for x in range(size - 1):
            if mod[y][x] == mod[y][x + 1] == mod[y + 1][x] == mod[y + 1][x + 1]:
                score += 3
    dark = sum(sum(r) for r in mod)
    return score + abs(dark * 20 - size * size * 10) // (size * size) * 10


def encode(text):
    """Return (matrix, version, mask) for text; matrix[y][x] is True=dark."""
    payload = text.encode("utf-8")
    for ver in range(1, 11):
        room = data_codewords(ver) * 8 - 4 - (8 if ver < 10 else 16)
        if len(payload) * 8 <= room:
            break
    else:
        raise ValueError(f"{len(payload)} bytes is too long for this encoder")
    words = make_codewords(payload, ver)
    mod, fn = function_map(ver)
    size = len(mod)
    for i, (x, y) in enumerate(data_order(size, fn)):
        if i < len(words) * 8:
            mod[y][x] = bool((words[i >> 3] >> (7 - (i & 7))) & 1)
    best = None
    for m, cond in enumerate(MASKS):
        trial = [row[:] for row in mod]
        for x, y in data_order(size, fn):
            if cond(x, y):
                trial[y][x] = not trial[y][x]
        put_format(trial, [r[:] for r in fn], size, m)
        score = penalty(trial)
        if best is None or score < best[0]:
            best = (score, m, trial)
    return best[2], ver, best[1]


def decode(matrix):
    """Read the matrix back (format bits, unmask, de-interleave, parse)."""
    size = len(matrix)
    ver = (size - 17) // 4
    bits = 0
    cells = [(8, i) for i in range(6)] + [(8, 7), (8, 8), (7, 8)]
    cells += [(14 - i, 8) for i in range(9, 15)]
    for i, (x, y) in enumerate(cells):
        bits |= int(matrix[y][x]) << i
    mask = ((bits ^ 0x5412) >> 10) & 7
    _, fn = function_map(ver)
    stream = []
    for i, (x, y) in enumerate(data_order(size, fn)):
        val = matrix[y][x] ^ MASKS[mask](x, y)
        if i % 8 == 0:
            stream.append(0)
        stream[-1] = stream[-1] << 1 | int(val)
    nblk, ecc_len = NUM_BLOCKS[ver], ECC_PER_BLOCK[ver]
    raw = raw_modules(ver) // 8
    n_short = nblk - raw % nblk
    short_len = raw // nblk
    blocks = [[] for _ in range(nblk)]
    k = 0
    for i in range(short_len + 1):
        for j in range(nblk):
            if i == short_len - ecc_len and j < n_short:
                continue
            blocks[j].append(stream[k])
            k += 1
    data = []
    for j, blk in enumerate(blocks):
        n = short_len - ecc_len + (0 if j < n_short else 1)
        if rs_remainder(blk[:n], rs_divisor(ecc_len)) != blk[n:]:
            raise ValueError("error-correction check failed")
        data += blk[:n]
    text = "".join(format(b, "08b") for b in data)
    cc = 8 if ver < 10 else 16
    assert text[:4] == "0100", "not byte mode"
    count = int(text[4:4 + cc], 2)
    body = text[4 + cc:4 + cc + count * 8]
    return bytes(int(body[i:i + 8], 2) for i in range(0, len(body), 8)).decode()
