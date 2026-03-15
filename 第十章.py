#10.1 10.2 10.3
# from pathlib import Path
#
# path = Path('python.txt')
# contents = path.read_text()
# print(contents)
# lines = contents.splitlines()
# for line in lines:
#     print(line)
#     new_line = line.replace('python','C')
#     print(new_line)

#10.6
# while True:
#     num1 = input("please enter first number:")
#     num2 = input("please enter second number:")
#
#     try:
#         sum = int(num1) + int(num2)
#         print(sum)
#         break
#     except ValueError:
#         print("please enter ture number!！")
#         num = input("Do you want try again?\n(enter q to stop and enter any other str to continue)")
#         if num == 'q':
#             break
#         continue

#10.10
from pathlib import Path

def count_word():
    word = content.split()
    new_word = len(word)
    # need_word = input("Your need find word number:  ")
    # result = need_word
    # answer = result.lower().count(need_word.lower())
    # print(answer)
    print(new_word)

path  = Path(input("please enter your file place : "))
try:
    content = path.read_text(encoding='utf-8')
except FileNotFoundError:
    print('Sorry not find file')
else:
    count_word()