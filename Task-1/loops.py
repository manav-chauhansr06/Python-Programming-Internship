# Python Programming Internship - Task 1
# for, while, break, continue and pass

print("For loop:")
for number in range(1, 6):
    print(number)

print("\nEven numbers using continue:")
for number in range(1, 11):
    if number % 2 != 0:
        continue
    print(number)

print("\nWhile loop:")
count = 1
while count <= 5:
    print(count)
    count += 1

print("\nBreak example:")
for number in range(1, 10):
    if number == 5:
        break
    print(number)

def placeholder():
    pass

placeholder()
