from collections import Counter
import sys

waypoints = "roygbv"

instr = sys.stdin.read().strip()

pos = 0
for ch in instr:
    idx = waypoints.index(ch)

    step = idx - (pos % len(waypoints))
    if step <= 0:
        step += len(waypoints)

    pos += step

print('part 1:', pos)


counts = Counter(instr)

waypoints_desc = (waypoints[0] + waypoints[1:][::-1])

max_dist = 0
prev_ch = 'r'
for ch in waypoints_desc:
    if counts[ch] > 0:
        # print(ch, counts[ch])
        max_dist += counts[ch] * len(waypoints) - (waypoints_desc.index(ch) - waypoints_desc.index(prev_ch))

        prev_ch = ch

print('part 2:', max_dist)
