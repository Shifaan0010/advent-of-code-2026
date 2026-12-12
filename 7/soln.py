import re
import sys

# from sympy import solve, symbols, Matrix
# from sympy.vector import CoordSys3D

import numpy as np
from functools import cache
from collections import defaultdict

sys.setrecursionlimit(10000)

labels = set()
eqns = []

# def solve_pos(label, positions, froms, betweens):
#     stack = []
#
#     @cache
#     def solve(label):
#         if label in stack:
#             raise Exception("infinite loop")
#
#         stack.append(label)
#         res = solve2(label)
#         stack.pop()
#
#         return res
#
#     def solve2(label):
#         if label in positions:
#             print(label, positions[label][0])
#
#             return positions[label][0]
#
#         if label in froms:
#             for l2, off in froms[label]:
#                 if l2 not in stack:
#                     print(label, 'from', (l2, off))
#
#                     try:
#                         return off + solve(l2)
#                     except:
#                         pass
#                 else:
#                     print('skipping', label, 'from', (l2, off))
#
#         if label in betweens and label not in stack[:-1]:
#             for (x2, l2), (x3, l3) in betweens[label]:
#                 if l2 not in stack and l3 not in stack:
#                     print(label, 'between', ((x2, l2), (x3, l3)))
#
#                     try:
#                         return x2 * solve(l2) + x3 * solve(l3)
#                     except:
#                         pass
#                 else:
#                     print('skipping', label, 'between', ((x2, l2), (x3, l3)))
#
#
#
#         raise Exception("no eqn for %s", label)
#
#     return solve(label)
#
#
# positions = defaultdict(list)
# froms = defaultdict(list)
# betweens = defaultdict(list)

for line in sys.stdin:
    if (match := re.match(r'(\w+) is at (\d+),(\d+)', line)) != None:
        # print(f'{match.group(1)} = ({match.group(2)},{match.group(3)})')

        a = match.group(1)

        pos = np.array((int(match.group(2)), int(match.group(3))))

        labels.add(a)
        eqns.append(({ a: 1 }, pos))

        # positions[match.group(1)].append(pos)

        # a = symbols(match.group(1))
        #
    elif (match := re.match(r'(\w+) is ([+-]\d+),([+-]\d+) from (\w+)', line)) != None:
        # print(f'{match.group(1)} = {match.group(4)} + ({match.group(2)},{match.group(3)})')

        a = match.group(1)
        b = match.group(4)
        pos = np.array((int(match.group(2)), int(match.group(3))))

        labels |= {a, b}
        eqns.append(({ a: 1, b: -1 }, pos))

        # froms[match.group(1)].append((match.group(4), pos))
        # froms[match.group(4)].append((match.group(1), -pos))

        # a = symbols(match.group(1))
        # b = symbols(match.group(4))
        #
    elif (match := re.match(r'(\w+) is between (\w+) and (\w+)', line)) != None:
        # print(f'{match.group(1)} = ({match.group(2)} + {match.group(3)}) / 2')

        a = match.group(1)
        b = match.group(2)
        c = match.group(3)

        labels |= {a, b, c}
        eqns.append(({ a: 2, b: -1, c: -1}, np.array([0, 0])))

        # betweens[match.group(1)].append(((0.5, match.group(2)), (0.5, match.group(3))))
        # betweens[match.group(2)].append(((2, match.group(1)), (-1, match.group(3))))
        # betweens[match.group(3)].append(((2, match.group(1)), (-1, match.group(2))))

        # a = symbols(match.group(1))
        # b = symbols(match.group(2))
        # c = symbols(match.group(3))
        #
        # eqns.append(2 * a - b - c)
    
# print(eqns)

# print(solve(Matrix(eqns), symbols('X')))

# print(solve_pos('X', positions, froms, betweens))

label_idx = sorted(labels)

M = np.array([[e[var] if var in e else 0 for var in label_idx] for e, _ in eqns])
b = np.array([b for _, b in eqns])

print(np.linalg.lstsq(M, b)[0][label_idx.index('X')])
