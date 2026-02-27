# 1. myDict.keys method
# student = {
#     "name" : "Varun Nandwal",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 98,
#         "math" : 95
#     }
# }
# print(student.keys())




# student = {
#     "name" : "Varun Nandwal",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 98,
#         "math" : 95
#     }
# }
# print(list(student.keys()))






# student = {
#     "name" : "Varun Nandwal",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 98,
#         "math" : 95
#     }
# }
# print(len(list(student.keys())))




# 2. myDict.values method
# student = {
#     "name" : "Varun Nandwal",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 98,
#         "math" : 95
#     }
# }
# print(student.values())





# student = {
#     "name" : "Varun Nandwal",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 98,
#         "math" : 95
#     }
# }
# print(list(student.values()))




# 3. myDict.items method
# student = {
#     "name" : "Varun Nandwal",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 98,
#         "math" : 95
#     }
# }
# print(student.items())








# student = {
#     "name" : "Varun Nandwal",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 98,
#         "math" : 95
#     }
# }
# print(list(student.items()))






# student = {
#     "name" : "Varun Nandwal",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 98,
#         "math" : 95
#     }
# }
# pairs = list(student.items())
# print(pairs[1])





# 4.myDict.get("key") method
# student = {
#     "name" : "Varun Nandwal",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 98,
#         "math" : 95
#     }
# }
# print(student.get("name"))   






# student = {
#     "name" : "Varun Nandwal",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 98,
#         "math" : 95
#     }
# }
# print(student.get("name2"))   # No error -> None





# 5.myDict.update(new dict) method
# student = {
#     "name" : "Varun Nandwal",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 98,
#         "math" : 95
#     }
# }
# student.update({"city" : "delhi","age" : 22})
# print(student)




# method 2
# student = {
#     "name" : "Varun Nandwal",
#     "subjects" : {
#         "phy" : 97,
#         "chem" : 98,
#         "math" : 95
#     }
# }
# new_dict = {"city" : "delhi","age" : 22}
# student.update(new_dict)
# print(student)





student = {
    "name" : "Varun Nandwal",
    "subjects" : {
        "phy" : 97,
        "chem" : 98,
        "math" : 95
    }
}
new_dict = {"name" : "Virat Kohli","age" : 22}
student.update(new_dict)
print(student)