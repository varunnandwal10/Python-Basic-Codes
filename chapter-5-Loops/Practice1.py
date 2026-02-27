# nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# for el in nums:
#     print(el)   




nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 81)
x = 81

idx = 0
for el in nums:
    if (el == x):
        print("number found at idx", idx)   
    idx += 1