def count_smallest_instructions(instruction):
    n = len(instruction)

    for i in range(1, n + 1):
        seen = [None] * i
        valid = True
        for index in range(n):
            ch = instruction[index]
            if ch == "?":
                continue
            if seen[index % i] is not None and seen[index % i] != ch:
                valid = False
                break
            else:
                seen[index % i] = ch
        if valid:
            return i

    return 1

# instructions = ["??bg?v??", "????????", "??b?????", "r????g?", "o??v???y"]

total = 0
INPUT_FILE = "input.txt"

joined_barcode = "" #for part 2
with open(INPUT_FILE) as file:
    for line in file:
        total += count_smallest_instructions(line.strip())
        joined_barcode += line.strip()


print(total)


print(count_smallest_instructions(joined_barcode))

#Part 1 space O(n) time O(n * c * m)
#Part 2 same