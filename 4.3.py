# for num in range(1,21):
#     print(num)
# numbers = list(range(1,1000001))
# print(sum(numbers))

# numbers = list(range(1,21,2))
# for number in numbers:
#     print(number,end=" ")

# cubes = []
# for i in range(1,11):
#     cubes.append(i**3)
# print(cubes)

cubes = [cubes**3 for cubes in range(1,11)]
print(cubes)