# f = open("practice.txt","w")
# f.write("hi everyone")
# f.write("\nwe are learning file I/O")
# f.write("\nusing java")
# f.write("\ni like programming in java")
# f.close()



# with open("practice.txt","w")as f:
#     f.write("hi everyone\nwe are learning file I/O\nusing java\ni like programming in java")




# with open("practice.txt","r")as f:
#     data = f.read()

# new_data = data.replace("Java","Python")
# print(new_data)

# with open("practice.txt","w")as f:
#     f.write(new_data)






# word = "learning"
# with open("practice.txt","r")as f:
#    data = f.read()

#    if(data.find(word) != -1):
#       print("found")
#    else:
#       print("not found")




# def check_for_word():
#     word = "learning"
#     with open("practice.txt","r")as f:
#           data = f.read()

#     if(data.find(word) != -1):
#         print("found")
#     else:
#         print("not found")


# check_for_word()






# def check_for_line():
#     word = "rgy"
#     data = True
#     line_no = 1
#     with open("practice.txt","r")as f:
#      while data:
#         data = f.readline()
#         if(word in data):
#             print(line_no)
#             return
#         line_no += 1
#     return -1

# print(check_for_line()) 







count = 0
with open("practice.txt","r")as f:
    data = f.read()

    nums = data.split(",")
    for val in nums:
       if(int(val) %2 == 0):
            count += 1

print(count)



    