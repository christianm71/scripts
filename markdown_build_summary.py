#!/usr/bin/env python3

import re
import sys

file_name = sys.argv[1]

# =================================================================================================
with open(file_name) as file:
    buffer = file.read()

buffer_final = ""
summary_buffer = """
## Summary

"""

previous_line = None

for line in buffer.split("\n"):
    if re.match(r"##\s", line):
        title = re.sub(r"##\s", "", line)

        title_link = re.sub(r"[^\w\-]", "-", title)
        title_link = re.sub(r"-{2,}", "-", title_link)

        if not re.match(r'<a id="', line):
            buffer_final += f'\n---\n\n<a id="{title_link}"></a>\n'

        summary_buffer += f"- [{title}](#{title_link})\n"

    buffer_final += line + "\n"

    previous_line = line

buffer_final = re.sub(r"(\n\-{3}\n+\-{3}\n){2,}", r"\n\-{3}\n\n", buffer_final)

print(summary_buffer)
print(buffer_final)
