def is_even(n):
    return n % 2 == 0

def find_max(a, b, c):
    return max(a, b, c)

def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Test Activity 6 functions
print(is_even(4))    
print(is_even(7))    
print(find_max(5, 2, 8))  
print(factorial(5))  