# ============================================================
# PYTHON ADVANCED FUNCTIONS - STUDY GUIDE
# ============================================================


# ============================================================
# TOPIC 1: GLOBAL vs LOCAL VARIABLES
# ============================================================
# - Global variables: defined OUTSIDE functions, accessible everywhere
# - Local variables: defined INSIDE functions, only accessible within them

global_greeting = "Hello from the Global Scope!"  # Global variable

def demonstrate_scope():
    local_greeting = "Hello from the Local Scope!"  # Local variable
    print(global_greeting)   # Can access global variable from inside
    print(local_greeting)    # Can access local variable inside function

demonstrate_scope()
# print(local_greeting)  # Would cause NameError - local vars don't exist outside!

# Modifying a global variable from inside a function requires 'global' keyword
counter = 0

def increment_counter():
    global counter          # Declare we want to modify the GLOBAL counter
    counter += 1
    print(f"Counter inside function: {counter}")

increment_counter()
increment_counter()
print(f"Counter outside function: {counter}")  # Still updated because of 'global'


# ============================================================
# TOPIC 2: COMPLEX DATA TYPES PASSED BY REFERENCE
# ============================================================
# - Primitive types (int, float, str, bool) are passed BY VALUE
#   → A copy is made. The original is NOT affected.
# - Complex types (list, dict, set) are passed BY REFERENCE
#   → The function receives the SAME object in memory. Changes WILL affect the original!

print("\n--- Passed by Value (Primitive) ---")
def try_to_change_number(num):
    num = 999               # Only changes the LOCAL copy
    print(f"Inside function: {num}")

original_number = 42
try_to_change_number(original_number)
print(f"Outside function: {original_number}")  # Still 42 - unchanged!

print("\n--- Passed by Reference (Complex - List) ---")
def add_item_to_list(my_list):
    my_list.append("NEW ITEM")  # Modifies the ORIGINAL list in memory!
    print(f"Inside function: {my_list}")

shopping_list = ["Apples", "Bread", "Milk"]
add_item_to_list(shopping_list)
print(f"Outside function: {shopping_list}")  # List HAS been changed!

print("\n--- How to AVOID modifying the original (use a copy) ---")
def safe_add_item(my_list):
    list_copy = my_list.copy()  # Creates a NEW independent copy
    list_copy.append("NEW ITEM")
    print(f"Inside function (copy): {list_copy}")

safe_add_item(shopping_list)
print(f"Outside function (original): {shopping_list}")  # Original is now safe!


# ============================================================
# TOPIC 3: FUNCTIONS AS FIRST CLASS CITIZENS
# ============================================================
# In Python, functions are "first class citizens" because they can be:
# 1. Assigned to a variable
# 2. Passed as an argument to another function
# 3. Returned from another function
# 4. Stored in data structures (lists, dicts)

print("\n--- 1. Assigning a function to a variable ---")
def greet(name):
    return f"Good day, {name}!"

say_hello = greet           # Assigning the function itself (no parentheses!)
print(say_hello("Alice"))   # Calling it via the variable

print("\n--- 2. Passing a function as an argument ---")
def apply_operation(value, operation_fn):
    """This function accepts another function as an argument."""
    return operation_fn(value)

def double(x):
    return x * 2

def square(x):
    return x ** 2

print(apply_operation(5, double))   # Passes 'double' function as argument → 10
print(apply_operation(5, square))   # Passes 'square' function as argument → 25

print("\n--- 3. Returning a function from another function ---")
def create_multiplier(factor):
    """Returns a NEW function that multiplies by the given factor."""
    def multiplier(number):
        return number * factor
    return multiplier       # Returns the function itself, not the result!

triple = create_multiplier(3)   # 'triple' is now a function that multiplies by 3
print(triple(10))               # Output: 30
print(triple(7))                # Output: 21

print("\n--- 4. Storing functions in a data structure ---")
operations = {
    "double": double,
    "square": square,
    "triple": triple
}
print(operations["double"](6))  # Calls double(6) → 12
print(operations["square"](4))  # Calls square(4) → 16


# ============================================================
# TOPIC 4: LAMBDA FUNCTIONS
# ============================================================
# A lambda is a small, anonymous (nameless) function defined in a single line.
# Syntax: lambda arguments: expression
# - Can only have ONE expression (no multiple lines)
# - Automatically returns the result of the expression
# - Best used for short, simple operations

print("\n--- Basic Lambda Examples ---")
add = lambda a, b: a + b
print(f"Lambda add(3, 4): {add(3, 4)}")        # Output: 7

multiply = lambda x, y: x * y
print(f"Lambda multiply(5, 6): {multiply(5, 6)}")  # Output: 30

is_even = lambda n: n % 2 == 0
print(f"Is 8 even? {is_even(8)}")              # Output: True
print(f"Is 7 even? {is_even(7)}")              # Output: False

print("\n--- Lambda with sorted() ---")
# Lambdas are very commonly used with built-in functions like sorted(), map(), filter()
students = [
    {"name": "Charlie", "grade": 85},
    {"name": "Alice", "grade": 92},
    {"name": "Bob", "grade": 78}
]
# Sort students by grade using a lambda as the 'key'
sorted_students = sorted(students, key=lambda s: s["grade"], reverse=True)
for student in sorted_students:
    print(f"  {student['name']}: {student['grade']}")

print("\n--- Lambda with map() ---")
# map() applies a function to every item in a list
numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(lambda n: n ** 2, numbers))
print(f"Original: {numbers}")
print(f"Squared:  {squared_numbers}")

print("\n--- Lambda with filter() ---")
# filter() keeps only items where the function returns True
scores = [45, 72, 88, 55, 91, 63, 79]
passing_scores = list(filter(lambda s: s >= 70, scores))
print(f"All scores:     {scores}")
print(f"Passing scores: {passing_scores}")

print("\n--- Lambda vs Regular Function ---")
# Regular function
def add_regular(a, b):
    return a + b

# Equivalent lambda
add_lambda = lambda a, b: a + b

print(f"Regular function: {add_regular(10, 5)}")   # Output: 15
print(f"Lambda function:  {add_lambda(10, 5)}")    # Output: 15
# Both produce the same result!