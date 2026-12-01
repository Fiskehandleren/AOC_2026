path = "/Users/carl/Downloads/input.txt"

with open(path, "r") as f:
    numbers = f.readlines()

numbers = [int(number.strip()) for number in numbers]

counter = {}
for number in numbers:
    if number in counter:
        counter[number] += 1
    else:
        counter[number] = 0


first = sorted(counter.items(), key=lambda x: x[1], reverse=True)[:3]
print(first[0][0] * first[1][0] * first[2][0])

second = sorted(counter.items(), key=lambda x: x[1], reverse=False)[:3]
print(second[0][0] * second[1][0] * second[2][0])
