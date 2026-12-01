INPUT_FILE = "input.txt"

frequency = {}

with open(INPUT_FILE) as file:
    for line in file:
        key = int(line.strip())
        if key in frequency:
            frequency[key] += 1
        else:
            frequency[key] = 1

top = sorted(frequency.items(), key=lambda x: x[1], reverse=True)

print(f"Top three: {top[0][0] * top[1][0] * top[2][0]}")
print(f"Last three: {top[-1][0] * top[-2][0] * top[-3][0]}")

#Time complexity O(n + m log m)
#Space complexity O(m) - we store just map elems and sorted list