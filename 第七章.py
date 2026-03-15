#7.1
# car = input('what car do you want:')
# print("Let me see if i can find you car ")

#7.2
# party_numbers = input('How many people are in you party tonight?:')
# party_numbers = int(party_numbers)
# if party_numbers >= 8:
#     print('Sorry,there is no enough place  to provide' )
# else:
#     print('welcome to our restaurant ')

#7.3
# number = input('randomly input a number:')
# number = int(number)
# if number%10 == 0:
#     print(number,'is divisible by 10')
# else:
#     print(number,f'is not divisible by 10 and surplus is {number%10}')

#7.4
# prompt ='What topping would you like on your pizza?: \n'
# topping = input(prompt)
# while topping !='quit':
#     print(f'Ok, i will join {topping} for you')
#     if topping == 'quit':
#         print('Thank you')
#     else:
#         break
# print('if enough please enter "quit" to submit')

#7.5
# while True:
#     prompt = input('please input your age :')
#     if  prompt.isdigit():
#         prompt =int(prompt)
#         break
#     else:
#         print("please enter a valid number")
#
# if prompt<3:
#     print(f"{prompt} age is free!")
# elif prompt<=12:
#         print (f"{prompt}age need delivery 10$")
# else:
#         print (f"{prompt}age need delivery 15$")

# def get_valid_age():
#     while True:
#         try:
#             prompt = int(input("please input your age:"))
#             if 0<prompt<120 :
#                 return prompt
#             print("please input true age!!")
#         except ValueError:
#             print("please enter a valid number!!")
# def price(age):
#     if age<3:
#         print(f"{age} age is free!")
#     elif age<=12:
#         print (f"{age} age need delivery 10$")
#     else:
#         print (f"{age} age need delivery 15$")
# """用户是否要继续"""
# while True:
#     age = get_valid_age()
#     price(age)
#     afterwards = input("Do you want to continue? (yes/no)\n\t:")
#     if afterwards == 'yes':
#         continue
#     elif afterwards == 'no':
#         break


 #7.8
# sandwich_orders = ['veggie', 'grilled cheese', 'turkey', 'roast beef']
# finished_sandwiches = []
# while sandwich_orders:
#     sandwich_order = sandwich_orders.pop()
#     print(f"I made your {sandwich_order}.")
#     finished_sandwiches.append(sandwich_order)
# print("Your sandwich is finished!:")
# for sandwich in finished_sandwiches:
#     print(sandwich)

 #7.9
# sandwich_orders = [
# 'pastrami', 'veggie', 'grilled cheese', 'pastrami',
# 'turkey', 'roast beef', 'pastrami']
# finished_sandwiches = []
# print("Sorry pastrami has been sellout")
# while 'pastrami' in sandwich_orders:
#     sandwich_orders.remove('pastrami')
# while sandwich_orders:
#     sandwich_order = sandwich_orders.pop()
#     finished_sandwiches.append(sandwich_order)
# print(finished_sandwiches)

def two_sum(nums:list[int],target:int)->list[int]:
    while True:
        store = {}
        value = target-nums
        for i,num in enumerate(nums):
            if value in store:
                return [store[value],i]
            store[num]=i
    return[]











