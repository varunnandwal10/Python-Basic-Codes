# class Person:
#     name = "anonymous"

#     def changeName(self, name):
#         Person.name = name

# p1 = Person()
# p1.changeName("Rahul Kumar")
# print(p1.name)
# print(Person.name)








# class Person:
#     name = "anonymous"

#     def changeName(self, name):
#         self.__class__.name = "Rahul"

# p1 = Person()
# p1.changeName("Rahul Kumar")
# print(p1.name)
# print(Person.name)








class Person:
    name = "anonymous"

    @classmethod
    def changeName(cls, name):
        cls.name = name
        
p1 = Person()
p1.changeName("Rahul Kumar")
print(p1.name)
print(Person.name)