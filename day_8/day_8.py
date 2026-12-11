from math import ceil, floor

seed = "bvdhtkmq"
start = 1351 + 100000000000000
length = 16

i = 0
while len(seed) < start + length:
    seed += seed[i:2*i + 1][::-1]
    print(len(seed))
    i += 1

print(seed[start-1: start+length-1])
