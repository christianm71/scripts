#!/usr/bin/env python3

import json
import re
import sys

html_file = sys.argv[1]

with open(html_file) as file:
    buffer = file.read()

# for label in ["HREF", "ADD_DATE", "ICON", "LAST_MODIFIED"]:
for label in ["ADD_DATE", "ICON", "LAST_MODIFIED"]:
    buffer = re.sub(r'\b%s="[^"]*"' % label, r"", buffer)

buffer = re.sub(r"<p>", r"", buffer)
buffer = re.sub(r"<DT>", r"", buffer)

for label in ["A", "H3"]:
    buffer = re.sub(r"<%s\s*>" % label, r"", buffer)
    buffer = re.sub(r"</%s>" % label, r"", buffer)

print(buffer)
