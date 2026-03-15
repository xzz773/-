#两数之和
def get_numbers_from_user():
    """获取用户输入的数字列表"""
    while True:
       try:
           prompt = input("please enter list of numbers:")
           prompt = [int(x) for x in prompt.split()]
           if prompt:
               return prompt
       except ValueError:
           print("Please fill in as required!!")
# def twosum(nums,target=6):
#     """获取目标值"""
#     n = len(nums)
#     for i in range(n):
#         for j in range(i+1,n):
#             if nums[i]+nums[j]==target:
#                 return [i,j]
#     return [ ]


def two_sum(nums,target=6):
    seen = {}
    for i,num in enumerate(nums):
        gap = target - num
        if gap in seen:
            return(seen[gap],i)
        seen[gap] = i
    return[]


"""用户是否要继续"""
while True:
    nums = get_numbers_from_user()
    print(two_sum(nums))
    if __name__ == "__main__":
        afterwards = input("Do you want to continue? (yes/no)\n:")
        if afterwards == 'yes':
            continue
        elif afterwards == 'no':
            break




