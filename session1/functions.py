# Functions
# 10, 20, 30

# def -> keyword to define a function
# a, b, c -> parameters
def abc(a, b, c): 
    sum = a + b + c
    return sum

def sum_of_all_nums_in_list(numbers): 
    sum = 0
    for num in numbers:
        sum += num
    return sum



# LIST - Mutable
numbers = [10, 20, 'Tanishq', True, 56.00]

print(numbers)



# TUPLE - Immutable
numbers_tuple = (10, 20, 20, 'Tanishq', True, 56.00)
print(numbers_tuple[0])


numbers_set = {10, 20, 20, 'Tanishq', True, 56.00}
num_set = {45, 20, 40, 14, 45, 20, 40, 14}
# print(num_set)


student = {
    'name': 'Tanishq',
    'age': 20,
    'course': 'B.Tech',
    ('height', 'weight'): 5.8
}
student['name'] = 'Yash'
print(student['name'])