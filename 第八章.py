#8.3
# def make_shirt(suit,word):
#     print(f"\nI need to make a {suit} shirt")
#     print(f'\n{word}')
# make_shirt("large","I like Python")
# make_shirt(word="Happy every day",suit="medium")
from _ast import While


#8.6
# def city_country(city,country):
#     return f'{city},{country}'
# result = city_country("Santiago","Chile")
# print(result)

#8.7
# def make_album(name,album):
#     return {'people': name,'album_name': album}
# print(make_album('metallica', 'ride the lightning'))

#8.8
# def make_album():
#     while True:
#         singer = input("please input your singer(enter 'q' to quit ):")
#         album_name = input("please input his/her album name:")
#         if singer == 'q':
#             break
#         return {"singer":singer,"album_name":album_name}
# while True:
#     print(make_album())

# def show_message(messages):
#     for message in messages:
#         print(message)
# messages =  ["hello there", "how are u?", ":)"]
# show_message(messages)


# old_messages = ["hello there", "how are u?", ":)"]
# new_messages = []
# def send_messages():
#     while old_messages:
#         old_message = old_messages.pop()
#         print(old_message)
#         new_messages.append(old_message)
# send_messages()
# print(old_messages)
# print(new_messages)

# def make_sandwich(*items):
#         print('Your sandwich burdening:')
#         for item in items:
#             print(item)
#         print("Your sandwich is ready!!!")
# make_sandwich('roast beef', 'cheddar cheese', 'lettuce', 'honey dijon')

# def make_car(er,model,**messages):
#     new_car = {'manufacturer':er,'model':model,**messages}
#     return new_car
# car = make_car('subaru', 'outback', color='blue', tow_package=True)
# print(car)

from leet_code import *
get_numbers_from_user()
two_sum(nums,target=6)



