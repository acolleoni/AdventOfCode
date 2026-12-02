file = open("input2.txt", "r")
input_text = file.read()
file.close()

waypoints = ["r", "o", "y", "g", "b", "v"]
current_position = 1
for char in input_text:
    while waypoints[current_position % (len(waypoints))] != char:
        current_position += 1
    current_position += 1
print(current_position - 1)