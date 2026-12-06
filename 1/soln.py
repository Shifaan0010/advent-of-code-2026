from functools import reduce
import sys

from collections import Counter

vals = [int(line.strip()) for line in sys.stdin]

cnts = Counter(vals)

print(reduce(int.__mul__, map(lambda a: a[0], cnts.most_common(3))))

print(reduce(int.__mul__, map(lambda a: a[1], sorted([(cnt, val) for val, cnt in cnts.items()])[:3])))

