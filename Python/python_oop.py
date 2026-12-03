#Python OOP concept for selenium work
'''
syntax:
class class_name
    data 1
    data 2
    data 3

    def function_name()
        statements

#Object Create
variabl_name=class_name()

'''
class student:
    id=11
    name="Abhinav Rajbanshi"

    def print_name(self):
        print("Hello :)")

S1=student()     #Object Creation
print(S1.name)
print(S1.id)
S1.print_name()

class car:
    def __init__(self, name, number):
        self.name=name
        self.number=number

    def print_name(self):
        print("My Car name is ", self.name)
    def print_number(self):
        print("My car number is ", self.number)

car1=car("Volkswagen", "0011")
car1.print_name()
car1.print_number()
