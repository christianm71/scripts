#!/usr/bin/env python3

import re
import sys

file_name = sys.argv[1]

# =================================================================================================
def extract_quoted(buffer: str, p: int) -> str | None:
    c = buffer[p]

    pattern = re.compile(
        rf"{c}{{3}}.*?{c}{{3}}",
        flags=re.DOTALL,
    )
    match = pattern.match(buffer, p)
    substring = match.group(0) if match else None

    if substring:
        return substring

    pattern = re.compile(
        rf"{c}.*?{c}",
        flags=re.DOTALL,
    )
    match = pattern.match(buffer, p)
    substring = match.group(0) if match else None

    return substring

# =================================================================================================
with open(file_name) as file:
    buffer = file.read()

strings_dict = {}
id = 0

while True:
    positions = []
    for letter in ["'", '"', "`", "ç"]:
        p = buffer.find(letter)
        if p != -1:
            positions.append(p)

    if len(positions) == 0:
        break

    p = min(positions)

    substring = extract_quoted(buffer, p)
    if substring is None:
        print(f"Error with positions={positions}, p={p}, c={buffer[p]}, substring={substring}")
        break

    while True:
        tag = "tag%04d" % id
        id += 1
        if not re.search(tag, buffer):
            break

    strings_dict[tag] = substring
    l = len(substring)
    print(f"substring={substring}")
    print(f"strings_dict={strings_dict}")

    buffer2 = re.sub(rf"(.{{{p}}})(.{{{l}}})", rf"\1{tag}", buffer, flags=re.DOTALL)

    if buffer == buffer2:
        print(f"Error with positions={positions}, p={p}, c={buffer[p]}")
        break

    buffer = buffer2
