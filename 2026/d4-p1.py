from itertools import product, permutations

file = open("input4.txt", "r")
input_text = file.readlines()
file.close()

def compareAttemptSolution(attempt, line):
    for index, char in enumerate(attempt):
        if line[index] != "?" and char != line[index]:
            return False
    return True

result=0
letters=['r','o','y','g','b','v']
for line in input_text:
    line=line.strip()
    line_letters = set()
    for char in line:
        if char != '?':
            line_letters.add(char)

    attempt_length=len(line_letters)

    if attempt_length == 0:
        result+=1
        continue

    match_found=False

    for permutation in list(permutations(line_letters, attempt_length)):
        attempt=("".join(permutation)*(int(len(line)/attempt_length)+1))[0:len(line)]
        if compareAttemptSolution(attempt, line):
            match_found=True
            result+=attempt_length
            break
    
    while not match_found:
        attempt_length+=1
        for combination in list(product(line_letters, repeat=attempt_length)):
            attempt=("".join(combination)*(int(len(line)/attempt_length)+1))[0:len(line)]
            if compareAttemptSolution(attempt, line):
                match_found=True
                result+=attempt_length
                break

print(result)