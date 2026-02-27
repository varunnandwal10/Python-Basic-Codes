light = "red"

if(light == "red"):
    print("stop")

elif(light == "green"):
    print("go")

elif(light == "yellow"):
    print("have")

else:
    print("light is broken")

print("end of code")



marks = int(input("Enter student marks : "))
if(marks>=90):
    grade = "A"
elif(marks>=80 and marks<90):
    grade = "B"
elif(marks>=70 and marks<80):
    grade = "C"
else:
    grade = "D"

print("grade of the students->",grade)