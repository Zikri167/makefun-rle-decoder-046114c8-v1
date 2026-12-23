import os


def main():
    name = os.listdir("/input")[0]
    data = os.read(os.open("/input/" + name, os.O_RDONLY), 1048576)

    # Split the pairs apart in C: deleting digits leaves the letters in
    # order, and turning letters into commas lets split() hand back each
    # count's digit bytes. Rows are indexed directly by the letter's byte
    # value and keyed by those digit bytes, so a common run is one dict
    # lookup per pair instead of a Python step per input byte. Counts past
    # the table (and the final one, whose digits carry the trailing LF)
    # fall back to int() and a fresh repeat. Small inputs get a shallow
    # table so building it cannot dwarf the decode itself.
    limit = 65 if len(data) > 8192 else 10
    rows = [None] * 97
    for code in range(97, 123):
        letter = bytes((code,))
        rows.append({str(i).encode(): letter * i for i in range(limit)})

    letters = data.translate(None, b"0123456789\n")
    counts = data.translate(
        bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b"," * 26)).split(b",")
    del counts[0]

    parts = [run if (run := rows[letter].get(raw)) is not None
             else bytes((letter,)) * int(raw.strip() or b"0")
             for letter, raw in zip(letters, counts)]
    parts.append(b"\n")

    out = os.open("/output/" + name[:-2] + "out", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    os.write(out, b"".join(parts))


main()
