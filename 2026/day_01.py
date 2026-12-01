import math

list_1 = []

with open("./inputs/Day 1.txt", "r") as start_data:
    for line in start_data:
        value = line.strip().split()
        list_1.append(int(value[0]))

counts = {
    n: list_1.count(n) for n in list_1
}


top_3 = sorted(counts, key=counts.get, reverse=True)[:3]
p1_ans = math.prod(top_3)

bottom_3 = sorted(counts, key=counts.get)[:3]
p2_ans = math.prod(bottom_3)

print(f"P1 ans: {p1_ans} | P2 ans: {p2_ans}")