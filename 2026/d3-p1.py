file = open("input3.txt", "r")
input_text = file.read()
matrix = input_text.split("\n")
file.close()

squares = set()
for i, line in enumerate(matrix):
    for j, char in enumerate(line):
        if char == "#":
            # find all the "#" on the same line and check if we can make a square with them
            for k, char2 in enumerate(line):
                if k>j and k-j+i < len(matrix) and char2 == "#":
                    if matrix[k-j+i][j]=="#" and matrix[k-j+i][k]=="#":
                            #string encoding of "#" positions in the square:
                            #"first row - first col - second col" (second row = k-j+i)
                            squares.add(str(i) + "-" + str(j) + "-" + str(k))

print(len(squares))
