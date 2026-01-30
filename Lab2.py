import math

x = float(input("x = "))
y = float(input("y = "))

if x > 0 and y > 0:
    x = math.sqrt(x)
    y = math.sqrt(y)
elif (x > 0 and y <= 0) or (x <= 0 and y > 0):
    x = x ** 2
    y = y ** 2
else:
    x = abs(x)
    y = abs(y)

print("Нәтиже:")
print("x =", x)
print("y =", y)
