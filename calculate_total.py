# ============================================
# PYTHON INPUT ARGUMENTS DEMONSTRATION
# ============================================

# 1. Function with primitive arguments (int, float) - SPECIFIED AT DEFINITION
def calculate_total(price, quantity, discount=0):
    """
    Calculates total price with an optional discount.
    The arguments (price, quantity, discount) are accessed 
    by the function to perform this calculation.
    """
    subtotal = price * quantity
    total = subtotal - (subtotal * discount)
    return total

# 2. Function with a complex data type (list)
def calculate_average(grades_list):
    """
    Input arguments can be complex types like lists.
    """
    return sum(grades_list) / len(grades_list)

# 3. Mixing different data types
def register_student(name, age, grades, active=True):
    """
    A function where information is passed in using multiple types:
    string (name), integer (age), list (grades), and boolean (active).
    """
    average = calculate_average(grades)
    print(f"\n--- Student Profile ---")
    print(f"Name    : {name}") # String
    print(f"Age     : {age}")  # Integer
    print(f"Average : {average:.1f}") # Calculated from List
    print(f"Status  : {'Active' if active else 'Inactive'}") # Boolean

# ============================================
# INVOKING THE FUNCTIONS (Passing Values)
# ============================================

# The user specifies values (35.0, 2, 0.05) that are associated with the arguments
final_bill = calculate_total(35.0, 2, 0.05)
print(f"Final Bill: ${final_bill:.2f}")

# Invoking the function with a complex type (List)
my_grades = [85, 90, 78, 92]
register_student("Alice Smith", 21, my_grades)

# Invoking with different values for another result
register_student("Bob Jones", 23, [60, 55, 70], active=False)