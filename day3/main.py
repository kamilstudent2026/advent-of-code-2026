# INPUT_FILE="test_input.txt"
INPUT_FILE="input.txt"

forest = []
with open(INPUT_FILE) as file:
    for line in file:
        forest.append(list(line.strip()))
WIDTH = len(forest[0])
HEIGHT = len(forest)

def squreExists(corner_x_1, corner_x_2, row):
    distance = corner_x_2 - corner_x_1
    y = row + distance

    if y >= HEIGHT:
        return False

    return forest[y][corner_x_1] == "#" and forest[y][corner_x_2] == "#"

def countSquares(corners, row):
    count = 0
    for index in range(len(corners)):
        for forward_index in range(index+1, len(corners)):
            if squreExists(corners[index], corners[forward_index], row):
                count += 1
    return count

ans = 0
corners_in_rows_positions = []

for i in range(len(forest)):
    row = forest[i]
    corners = []
    for j in range(len(row)):
        column = forest[i][j]
        if column == "#":
            corners.append(j)
    ans += countSquares(corners, i)
    corners_in_rows_positions.append(corners) # this is for part 2

print(f"Part 1: {ans}")
#part 1 time O(n*m+p) space O(n*m)

#part 2

def canCount(x, y, dx, dy):
    new_x = x + dx
    new_y = y + dy

    return (
        0 <= new_x < WIDTH
        and 0 <= new_y < HEIGHT
        and forest[new_y][new_x] == "#")  #In python -1 seems overflow and return true, added 0 for boundary check

unique = set() #positions can duplicate

for primaryRow in range(len(corners_in_rows_positions) - 1): #last row is not necessary to check
    for primaryCol in range(len(corners_in_rows_positions[primaryRow])):
        primaryColumnPosition = corners_in_rows_positions[primaryRow][primaryCol]
        #Incepcja for for for for lol
        for forwardRow in range(primaryRow + 1, len(corners_in_rows_positions)):
            for forwardCol in range(len(corners_in_rows_positions[forwardRow])):
                forwardColumnPosition = corners_in_rows_positions[forwardRow][forwardCol]

                x1 = primaryColumnPosition
                y1 = primaryRow

                x2 = forwardColumnPosition
                y2 = forwardRow

                dx = x2 - x1
                dy = y2 - y1

                square = [
                    (x1, y1),
                    (x2, y2),
                ]
                # Clockwise rotation (x, y) is (-y, x) | counter clockwise (x, y) is (y, -x)
                if canCount(x1, y1, -dy, dx) and canCount(x2, y2, -dy, dx):
                    unique.add(tuple(
                        sorted([square[0], square[1], (x1 - dy, y1 + dx), (x2 - dy, y2 + dx)])
                    ))
                if canCount(x1, y1, dy, -dx) and canCount(x2, y2, dy, -dx):
                    unique.add(tuple(
                        sorted([square[0], square[1], (x1 + dy, y1 - dx), (x2 + dy, y2 - dx)])
                    ))


print(f"Part 2: {len(unique)}")

#Time complexity probably something like O(n^2), space O(n*m + a) (a is answer)