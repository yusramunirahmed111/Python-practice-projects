# ============================================# ======================================================
#                MINI PROJECTS SECTION
# ======================================================

print("\n\n================================")
print("         MINI PROJECT 1")
print("         SIMPLE CALCULATOR")
print("================================")

def calculator(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        return a / b
    else:
        return "Invalid Operator"

print("Calculator Example →", calculator(10, 5, "+"))
print("-" * 50)



print("\n================================")
print("         MINI PROJECT 2")
print("      NUMBER GUESSING GAME")
print("================================")

import random

secret = random.randint(1, 10)
guess = 5  # Example guess

if guess == secret:
    print("Correct Guess!")
else:
    print("Wrong Guess! Secret number was:", secret)
print("-" * 50)



print("\n================================")
print("         MINI PROJECT 3")
print("      TO-DO LIST (File Save)")
print("================================")

tasks = ["Buy milk", "Study Python", "Exercise"]

with open("todo.txt", "w") as f:
    for t in tasks:
        f.write(t + "\n")

print("To-do list saved to todo.txt!")
print("-" * 50)



print("\n================================")
print("         MINI PROJECT 4")
print("       PASSWORD GENERATOR")
print("================================")

import string
import random

def generate_password(length=8):
    chars = string.ascii_letters + string.digits
    password = "".join(random.choice(chars) for _ in range(length))
    return password

print("Generated Password →", generate_password(10))
print("-" * 50)



print("\n================================")
print("         MINI PROJECT 5")
print("   STUDENT MANAGEMENT SYSTEM")
print("================================")

students = {}

def add_student(name, age):
    students[name] = age

def show_students():
    return students

add_student("Ali", 20)
add_student("Tani", 18)

print("Students List →", show_students())
print("-" * 50)


print("\n🎉   Mini Projects Completed! 🎉")
