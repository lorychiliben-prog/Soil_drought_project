def double(value):
    return 2 * value

def factorial(value):
    result = value
    while value != 1:
        value -= 1
        result *= value
    return result