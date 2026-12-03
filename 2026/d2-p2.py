file = open("input2.txt", "r")
input_text = file.read()
file.close()

waypoints = ["r", "o", "y", "g", "b", "v"]

final_text = ''
start_point=0 #robots always start at a red waypoint
while len(final_text)<len(input_text):
    for i in range(len(waypoints)):
        attempt=waypoints[(start_point-i)%len(waypoints)]
        attempt_result=input_text.find(attempt)
        if attempt_result != -1:
            final_text += attempt
            input_text = input_text[:attempt_result] + '#' + input_text[attempt_result + 1:]
            break

current_position = 1
for char in final_text:
    while waypoints[current_position % (len(waypoints))] != char:
        current_position += 1
    current_position += 1
print(current_position - 1)
