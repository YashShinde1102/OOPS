#shared among instance of class#
#defined outside constructor 

class student: 

    class_year=2026
    num_students=0

    def __init__(self,name,age):
        self.name=name
        self.age=age
        student.num_students+=1


student1=student("ben10",15)
student2=student("sdn",10)
student3=student("doremon",55)


print(student1.age)
print(student2.age)
print(student.class_year)
print(student.class_year)
print(student.num_students)

print(f"My graduating class of {student.class_year} has {student.num_students} students")

print(student1.name)
