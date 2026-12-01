file = open('input1.txt', 'r')
lines = file.readlines()
frequency={}
for line in lines:
   if(frequency.get(int(line)) != None):
      frequency[int(line)] += 1
   else:
      frequency[int(line)] = 1
frequency = sorted(frequency.items(), key=lambda item: item[1])
print(frequency[0][0] * frequency[1][0] * frequency[2][0])