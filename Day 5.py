1. Create a Circle class and calculate area.

2. Create a Book class with title and author and display details.

3. Create a Person class and a Student class that inherits from class Library:
    def _init_(self, book_name, author):
        self.book_name = book_name
        self.author = author

    def display(self):
        print("Book Name:", self.book_name)
        print("Author:", self.author)

book1 = input("Enter Book 1 Name: ")
author1 = input("Enter Author 1 Name: ")

book2 = input("Enter Book 2 Name: ")
author2 = input("Enter Author 2 Name: ")

b1 = Library(book1, author1)
b2 = Library(book2, author2)

print("\nBook 1 Details:")
b1.display()

print("\nBook 2 Details:")
b2.display()it.

4. Create a School class with a class variable school_name and display it using a class method.

5.Rectangle Area
	Create a Rectangle class with:
	length
	breadth 
        Create a method area() to calculate and print the area.

6.Create Library management System application using class & Object and instance methods






1. 
class Circle:
    def __init__(self,r):
        self.r=r
    def area(self):
        return 3.14 * self.r * self.r
radius = float(input())
c=Circle(radius)
print(c.area())

2.
class Book:
          def __init__(self,t,a):
                 self.title=t
                 self.author=a
          def display(self):
                 print("Title:",self.title) 
                 print("Author:",self.author)
b1= Book("Wings  of Fire","A.P.J.Abdul Kalam")
b1.display()

3.
class Person:
          def Id(self):
                print("he has an id")
class Student(Person):
           def study(self):
                  print("he is studying")
s1=Student()
s1.Id()
s1.study


4.

class School:
          school_name="vvs"
          @classmethod
          def display_school(cls):
                 print("School name:",cls.school_name)
school.display_school()

5.
class Rectangle:
           def __ init__(self,l,b):
                 self.length=l
                 self.breadth=b
          def area(self):
                 print("Area=",self.length*self.breadth)
r1=Rectangle(10,5)
r1.area()

6.
class Library:
    def _init_(self, book_name, author):
        self.book_name = book_name
        self.author = author

    def display(self):
        print("Book Name:", self.book_name)
        print("Author:", self.author)

book1 = input("Enter Book 1 Name: ")
author1 = input("Enter Author 1 Name: ")

book2 = input("Enter Book 2 Name: ")
author2 = input("Enter Author 2 Name: ")

b1 = Library(book1, author1)
b2 = Library(book2, author2)

print("\nBook 1 Details:")
b1.display()

print("\nBook 2 Details:")
b2.display()
                