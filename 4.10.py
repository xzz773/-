#4.10
# shops = ['phone','ipad','bread','milk','book','fruits','vagetable','paper','computer']
# print(f"The first three items in the list are {shops[0:3],}")
# print(f"Three items from the middle of the list are {shops[3:6]}")
# print(f"the last items in the list are {shops[6:]}")
#4.11
my_fruits = ['banana','watermelon','lenmon']
friend_fruits = my_fruits[:]
my_fruits.append('apple')
friend_fruits.append('orange')
# for fruit_1 in my_fruits:
#     print(fruit_1,end = ' ')
print(' '.join(my_fruits))
print()
for fruit_2 in friend_fruits:
    print(fruit_2,end = ' ')