import sys

def gen_pass(seed, start, length):
    pswd = seed

    i = 0
    while len(pswd) < start + length:
        pswd += pswd[i:i+i+1][::-1]
        i += 1

        print(pswd)

    return pswd[start-1:start-1+length]



lines = sys.stdin.readlines()

seed = lines[0].strip().split(' ')[1]

start = int(lines[1].split(' ')[2])
length = int(lines[2].split(' ')[2])

print('part 1:', gen_pass(seed, start, length))

