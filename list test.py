#3.4for循环法
# guest_list = ['yy','dmx','kjr','hjh','zy']
# for guest in guest_list:
#     message = (f'hello!{guest.title()} could you please come to my dinner party?')
#     print(message)

#切片,其中{}用来嵌入变量
# guest_list = ['yy','dmx','kjr','hjh','zy']
# for guest_list in guest_list[:]:
#     print(f'hello! {guest_list.title()} could you please come to my dinner party?')

guest_list = ['yy','dmx','zjh','hjh','lyl']#列表
print(f"{guest_list[2]} can't join this time dinner party")#访问元素
guest_list.insert(0,'zsh')#插入元素
print(f'the new list adapt to: {",".join(guest_list).title()}')#join间隔
del guest_list[3]#删除
print(f'the second list adapt to: {",".join(guest_list).title()}')#join间隔
message = "we reserve a lager table"
print(message)
guest_list.insert(0,'zjw')
guest_list.insert(3,'yj')
guest_list.append('xjx')#插入
print(f'the last list adapt to: {",".join(guest_list).title()}')
for guest in guest_list:#for循环
    print(f"hello! {guest.title()} long time long see,could you come to my dinner party? ")
#此处不用间隔是由于前面程序已经运行,注意python严格控制缩进表示运算级别
# guest = guest_list.pop()
# print(f"sorry {''.join(guest).title()}  there's no room at the table.")
# guest = guest_list.pop()
# print(f"sorry {''.join(guest).title()}  there's no room at the table.")
# guest = guest_list.pop()
# print(f"sorry {''.join(guest).title()}  there's no room at the table.")
for i in range(3):
    guest = guest_list.pop()
    print(f"Sorry {''.join(guest).title()}  there's no room at the table.")#不能将guest删去因为它是一个变量而guest_list是一个列表
print(f"remaing guest : {guest_list}".title())