def int_to_string(n):
    result = ""
    while n > 0:
        result = chr(n % 10 + 48) + result
        n //= 10
    return result

number = int(input("Enter number: "))
print("String:", int_to_string(number))

