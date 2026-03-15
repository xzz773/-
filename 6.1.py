# messages = {'first_name':"zhu",
#             'last_name':"jun",
#             'age':18,
#             'living':"jiangxi province"}
# print(f"{messages['first_name']} {messages['last_name']}  is {messages['age']} years old and living in {messages['living']}")
# favorite_numbers = {
#                     'mandy': 42,
#                     'micah': 23,
#                     'gus': 7,
#                     'hank': 1_000_000,
#                     'maggie': 0,
#                     }
# for name,number in favorite_numbers.items():
#     print(f'{name.title()} favorite number is {number}')
# for i in range(1,11):#range(start,stop,step)
#     print(i)
# fruits = ['apple','banana','cherry']
# for i in range(len(fruits)):
#     print(i,fruits[i])

#6.6
# favorite_languages = {   'jen': 'python',
#     'sarah': 'c',
#     'edward': 'ruby',
#     'phil': 'python',}
# coders = {'phil', 'josh', 'david', 'becca', 'sarah', 'matt', 'danielle'}
# for name, favorite_languange in favorite_languages.items():
#     print(f'{name} favorite languages: {favorite_languange}!')
# for coder in coders:
#     if coder in favorite_languange:
#         print(f"Thank you for your interest！，{coder.upper()}")
#     else:
#         print(f"Sorry {name.upper()},you didn't join the poll,would you want to try?")

# people = []
# person = {
#     'first_name': 'eric',
#     'last_name': 'matthes',
#     'age': 46,
#     'city': 'sitka',
#     }
# people.append(person)
# person = {
#     'first_name': 'lemmy',
#     'last_name': 'matthes',
#     'age': 2,
#     'city': 'sitka',
#     }
# people.append(person)
# person = {
#     'first_name': 'willie',
#     'last_name': 'matthes',
#     'age': 11,
#     'city': 'sitka',
#     }
# people.append(person)
# for person in people:
#     print(f'{person['first_name']}{person['last_name']} now is {person['age']} and living in {person["city"]}')

#6.9
favorite_places = {
    'eric': ['bear mountain', 'death valley', 'tierra del fuego'],
    'erin': ['hawaii', 'iceland'],
    'willie': ['mt. verstovia', 'the playground', 'new hampshire']
    }
for name,locations in favorite_places.items():
        print(f'{name} favorite location have :')
        for location in locations:
            print(f'\t{location}')