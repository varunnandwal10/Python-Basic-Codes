# class Student:
#     def __init__(self, phy, chem, math):
#         self.phy = phy
#         self.chem = chem 
#         self.math = math
#         self.percentage = str((self.phy + self.chem + self.math) / 3) + "%"

#     def calcPercentage(self):
#         self.percentage = str((self.phy + self.chem + self.math) / 3) + "%"

# stud1 = Student(98, 96, 90)
# print(stud1.percentage)

# stud1.phy = 78
# print(stud1.phy)
# stud1.calcPercentage()
# print(stud1.percentage)








class Student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem 
        self.math = math
        
    @property
    def percentage(self):
        return str((self.phy + self.chem + self.math) / 3) + "%"

stud1 = Student(98, 96, 90)
print(stud1.percentage)

stud1.phy = 78
print(stud1.percentage)