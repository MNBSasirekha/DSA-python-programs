# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
        
#     @staticmethod #used when we don't wnat to pass the self parameter in a function 
#     def hello():
#         print("hello")

#     def display(self):
#         print(self.name,self.marks)
    

# s=Student("sasi",[2,3,4])
# s.hello()
# s.display()

# class Account:
#     def __init__(self,acc_no,acc_pass):
#         self.acc_no=acc_no
#         self.__acc_pass=acc_pass

#     def reset_pass(self):
#         print(self.__acc_pass)

# acc=Account("12345","abcde")
# print(acc.acc_no)
# acc.reset_pass()
# print(acc.__acc_pass)

# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks

# s=Student("sasi",99)
# print(s.name)
# print(s.marks)
# del s
# print(s.name)
# print(s.marks)

# class Student:
#     __name="anonymous" 
# #the two underscores in front of the variable or method help keep it unaccessible outside the class and keep it private 
#     def __hello(self):
#         print("Hello,World")

#     def welcome(self):
#         self.__hello()

# s=Student()
# s.welcome()
# s.__hello()

# class Minato:
#     def __init__(self,name):
#         self.name=name

#     @staticmethod
#     def hokage():
#         print("Minato was a hokage")

#     def Rasengan(self):
#         print("Minato created Rasengan. He is the father of Naruto")

# class Naruto:
#     def __init__(self,surname):
#         self.surname=surname

#     def Ramen(self):
#         print("Naruto loves Ramen")

#     def Rasengan(self):
#         print("Naruto Mastered Rasengan")

# class Boruto(Naruto):
#     def __init__(self,name,surname):
#         super().__init__(surname) 
# #here the super() class refers to the parent class and inherits the value of the parameter surname that is of the parent class
#         self.name=name

#     def Burger(self):
#         print('Boruto loves sour burger')

#     def Rasengan(self):
#         print("Boruto modified rasengan and invented a new form")


# b=Boruto("uzumaki")
# print(b.surname)
# b.Ramen()
# b.Rasengan()


class Person:
    name="anonymous"

    def change_name(self,name):
        self.name=name #self.name changes the value of attribute inside the change_name() func only and not the "anonymous" outside the func
        self.__class__.name=name #the __class__ changes the value of name="anonymous"
        Person.name=name #this also does the same changes the name attribute in the Person class
    
    @classmethod #@classmethod is used to create function refering to class
    def person(cls,name): #here cls parameter is reference to the class Person itself
        cls.name=name

s=Person()
s.change_name("Hari")
s.person("Hari")
print(s.name)
print(Person.name)

""" 
"""