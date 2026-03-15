# manager_name = ('admin','mike','asia','sofia')
# manager_name = 'admin'
# if manager_name==('admin'):
#     print(f'hello {manager_name},would you like to see status report?')
# else:
#     print(f'hello {manager_name},thank you for logging in again')
# current_users = ['eric', 'willie', 'admin', 'erin', 'Ever']
# new_users = ['sarah', 'Willie', 'PHIL', 'ever', 'Iona']
# current_users_lower = {user.lower() for user in current_users}#集合推导式{xfor x in 可迭代对象}
# for new_user in new_users:
#     if new_user.lower()  in current_users_lower:
#         print(f"sorry,the {new_user} has already been taken")
#     else:
#         print(f"the {new_user} can be use")
# #5.11
# numbers = list(range(1,11))
# for number in numbers:
#     if number==1:
#         print(f"{number}的末尾加th")
#     elif number==2:
#         print(f"{number}nd")
#     else:
#         print(f'{number}th')
# messages = {'first_name':"zhu",
#             'last_name':"jun",
#             'age':18,
#             'living':"jiangxi province"}
# print(f"{messages['first_name']} {messages['last_name']}  is {messages['age']} years old and living in {messages['living']}")

x = " 25 "
x.strip()
x = int(x)
print(x)
