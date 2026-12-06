import re
import sys

def parse_btn(btn):
    if (match := re.match(r'\[(\d)\]', btn)) != None:
        return ('push', int(match.group(1)))
    elif (match := re.match(r'\[\*(\d)\]', btn)) != None:
        return ('mul', int(match.group(1)))
    elif (match := re.match(r'\[\/(\d)\]', btn)) != None:
        return ('div', int(match.group(1)))
    elif (match := re.match(r'\[(\d)->(\d)\]', btn)) != None:
        return ('repl', int(match.group(1)), int(match.group(2)))
    elif (match := re.match(r'\[oct\]', btn)) != None:
        return ('oct',)
    elif (match := re.match(r'\[bksp\]', btn)) != None:
        return ('bksp',)

    raise Exception("")


def exec_op(state, btn):
    match btn:
        case ('push', x):
            return 10 * state + x
        case ('mul', x):
            return state * x
        case ('div', x):
            return state // x
        case ('repl', x, y):
            return int(str(state).replace(str(x), str(y)))
        case ('oct',):
            return int(oct(state)[2:])
        case ('bksp',):
            return state // 10

    return state


def exec_op2(state, btn, max_digits=4):
    next_state = exec_op(state, btn)

    if next_state >= (10 ** max_digits):
        return state
    else:
        return next_state


def count_reachable(btns, depth: int) -> int:
    # def dfs(state, d):
    #     if state in visited:
    #         return
    #
    #     visited.add(state)
    #
    #     if d == 0:
    #         return
    #
    #     for btn in btns:
    #         next_state = exec_op(state, btn)
    #         dfs(next_state, d-1)

    def bfs(start_state, d):
        visited = { start_state }

        states = [start_state]
        for _ in range(d):
            states = {exec_op(st, btn) for st in states for btn in btns}
            visited |= states

            print(states)

        return visited

    visited = bfs(0, depth)

    print(visited)

    return sum(visited)


def count_reachable2(btns) -> int:
    visited = set()

    def dfs(state):
        print(state)

        if state in visited:
            return

        visited.add(state)

        for btn in btns:
            next_state = exec_op2(state, btn)

            if next_state != state:
                dfs(next_state)

    dfs(0)

    print('unreachable', set(range(10000)) - visited)

    return sum(visited)


sys.setrecursionlimit(10000)

btns = [parse_btn(s) for s in sys.stdin.read().strip().split()]

# print(count_reachable(btns, 3))
print(count_reachable2(btns))

