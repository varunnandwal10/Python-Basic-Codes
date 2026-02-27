class Student:
   college_name = "ABC college"
   name = "anonymous"   # class attributes

   def __init__(self, name, marks):
      self.name  =  name    # object attributes
      self.marks =  marks
      print("adding mew students database")

s1 = Student("virat",87)
print(s1.name,s1.marks)
print(Student.college_name)