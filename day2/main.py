INSTRUCTION = "rvbgrogovrbrgobrgbgrbvvgrovrogrggrrgbvrboborbgggbggrrgroggggobbrvorrborgrrvbgorrgbvggbbggrvvgroorgbbbvbgrrvbgvgrorgggvoggrrobgggbvggrggbvrbgorgrorgrgrrbbrborggrgbogbrgorvogrvobbgbggggbrbrrvbgggggrbovgvgobooovorvgovgrgrroovgrbgvgoovbgvgrrrorboogobgrvrvborrgrbgbvbovvbobvbggbggorbbrrbgbvbbrgooggrvgoobvgbvvgvvrvroobgbgrggvvorbrrogbrorogbgboggbgggrvgggovvbgbvoggvogrrorvbgggrrobrbvbvgrbgggvrrorrgggrrgobgrvrogvrrggrrgrgrbrbvrbbobooogbvbgggvbbggggrroovrbbvgbrgborgrggbrrvggvgbbrbgogbogvgovgrbbrvggogoggrrbgbggbgvvgoorbggbgvgogrbbrgbbbrgobvvbbbbbgrgbgoorobvogvbrrbbrbbrggbrovrvborrbrbroogrrgrgggvggvbgbvovgbbbrbgbrogggbvvrggvrvggbggvbggrbrggbroorbrbgrbrvbgvvggrobgvbrbvggrvgrbbbbgogbgrvoggobrrrgggvvrbbbrbbggrbrboobbbgogbbvrvvbbbrggvgbbbbggbggvvvgroggbvoggbgobrvbrvbgvgrrrgbgobrbgoggrrogvobggogggbrrbrogvoggbrgrvbgororgorrbbogggobggogobgbbggbvgrbgrrrgvbgborbggvrbvbrvrggbgrgobbrbborgbgggggrvbbrbrbggbbgrbobvgrrgrrbbgogvgrbbbobgbvrgvboobrorgvobgbboooggggrgrgr"
WAYPOINT = "roygbv"
WAYPOINT_LEN = len(WAYPOINT)

def print_instruction_distance(instruction):
    waypoint_positions = {char : i + 1 for i, char in enumerate(WAYPOINT)} #convert to dict with positions, safe because each is unique
    last = WAYPOINT[0]
    ans = 0

    for curr in instruction:
        curr_position = waypoint_positions[curr]
        last_position = waypoint_positions[last]

        if curr_position <= last_position:
            ans += WAYPOINT_LEN - last_position + curr_position
        else:
            ans += curr_position - last_position

        last = curr

    print(ans)

print_instruction_distance(INSTRUCTION)

# Time O(n) Space O(m)
#Part 2

instruction_counts = {char : 0 for char in WAYPOINT}

for instruction in INSTRUCTION:
    instruction_counts[instruction] += 1

res = ""
WAYPOINT_ORDER = WAYPOINT[0] + WAYPOINT[:0:-1] #Keep first waypoint and reverse ot

for point in WAYPOINT_ORDER:
    res += point * instruction_counts[point]

print(res)
print_instruction_distance(res)

#Time O(n) Space O(n)
