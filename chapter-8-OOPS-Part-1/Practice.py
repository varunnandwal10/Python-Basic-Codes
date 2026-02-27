class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks


    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("hi",self.name,"your avearge score is : ",sum/3)

s1 = Student("Virat kohli",[90, 97, 98])
s1.get_avg()


s1.name = "Anushka Sharma"
s1.get_avg()