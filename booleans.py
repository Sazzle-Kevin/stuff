# Operators

# 1. Arithmetic Operators:
a = 15
b = 4
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)  # Floor Division
print(a % b)  # Modulus
print(a**b)  # Exponentiation
# or
print(a + b, a - b, a * b, a / b, a // b, a % b, a**b)
print(" ")


# 2. Assignment Operators:
x = 10
x += 10
print(x)

x -= 10
print(x)

x *= 10
print(x)

x /= 10  # why float?
print(x)

print(" ")


# 3. Comparison Operators:
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

print(" ")


# 4. Logical Operators(Booleans):
is_python_fun = True
is_java_fun = False

print(is_python_fun and is_java_fun)
print(is_python_fun or is_java_fun)
print(is_python_fun, not is_java_fun)

print(is_python_fun and not is_java_fun)

print(" ")


# 5. Identify Operators:
list1 = [1, 2, 3]
list2 = list1
print(list1 is list2)
print(list1 is not list2)

list3 = [1, 2, 3]
print(list1 is list3)

print(" ")


# 6. Membership Operators:
text = "Python programming is fun!"
print("Python" in text)
print("Java" not in text)

print(" ")


# 7. Bitwise Operators:
a = 5
b = 3
print(a & b)  # Binär müssen beide wahr(1) sein - AND -
print(a | b)  # Binär muss eins von beiden wahr(1) sein - OR
print(a ^ b)  # Binär eines wahr(1) und eines falsch(0) sein - XOR
print(a << 1)  # Binär wird 0101 eins nach links geschoben -> 1010
print(b >> 1)  # Binär wird 0011 eins nach rechts geschoben -> 0001

print(" ")


# 8. Operator Precedence:
a = 3
print(a + a * a**a)
print(a + a * (a**a))  # *+ vor + oder +
print(a + (a * a**a))  # * vor +

# print((a + a) * a ** a) # ** vor *
# print(a + (a * a) ** a) # ** vor +
# print(a + a * (a ** a)) # * vor +
