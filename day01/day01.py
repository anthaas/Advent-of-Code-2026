#!/usr/bin/env python3

import math
from collections import Counter

with open("input.txt") as f:
    numbers = [int(line) for line in f]

values_by_frequency = [value for value, _ in Counter(numbers).most_common()]
print(math.prod(values_by_frequency[:3]))
print(math.prod(values_by_frequency[-3:]))
