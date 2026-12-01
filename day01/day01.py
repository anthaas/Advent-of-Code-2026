#!/usr/bin/env python3

from collections import Counter
import math

with open('input.txt') as f:
    input = f.read().splitlines()

sorted_by_occurence = [int(i[0]) for i in Counter(input).most_common()]
print(math.prod(sorted_by_occurence[:3]))
print(math.prod(sorted_by_occurence[-3:]))