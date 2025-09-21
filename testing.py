# this will be a test for how classes and dictionaries work

class Student:
    def __init__(self, name, age, grades):
        self.name = name
        self.age = age
        self.grades = grades

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print("Grades:")
        for subject, grade in self.grades.items():
            print(f"  {subject}: {grade}")

# Example usage:
student_data = {
    "name": "John Doe",
    "age": 20,
    "grades": {
        "Math": 90,
        "Science": 85,
        "English": 95
    }
}

# Creating a Student object using the provided dictionary
student = Student(student_data["name"], student_data["age"], student_data["grades"])

# Displaying student information using the class method
student.display_info()


class Food:
    def __init__(self, pizza, chicken):
        self.pizza = pizza
        self.chicken = chicken
        
    def display_food(self):
        print(f"P_cost: {self.pizza}") #f allow for you to read the value of self.pizza without turning it string
        print(f'C_cost: {self.chicken}')

p_cost = 10 
c_cost = 5  
        
food = {'p_cost': f'{p_cost}', 'c_cost': f'{c_cost}'}

food_place = Food(food["p_cost"], food["c_cost"])

food_place.display_food()

import pygame
