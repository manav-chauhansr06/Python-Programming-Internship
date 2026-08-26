# Python Programming Internship - Task 1
# Functions, parameters, return values and scope

def greet(name):
    return f"Welcome, {name}!"

def add_numbers(first, second):
    return first + second

def calculate_average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

user_name = input("Enter your name: ")
print(greet(user_name))

print("Sum:", add_numbers(10, 20))
print("Average:", calculate_average([10, 20, 30]))

message = "Global variable"

def show_scope():
    local_message = "Local variable"
    print(message)
    print(local_message)

show_scope()

square = lambda value: value * value
print("Square of 7:", square(7))
