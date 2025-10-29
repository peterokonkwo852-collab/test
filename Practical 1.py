print("Hello world")
a, b = 1, 2
print(a)
print(b)
print(a+b)
a, b = 12, 2
a, b = b, a
print(a)
print(b)
4.2
print(4.3)
a = 4.2 + 3.4
print(a)
print(type(7))
print(type("hello"))
print(type(3.0))
print(type(None))
def Square (x):
    return x * x

print(Square(7))

def square(x):
    return x * x

print(Square(2) + square(3))
print(Square(square(8)))

def square(x):
    return x * x

def sum_of_squares(x, y):
    return square(x) + square(y)
print(sum_of_squares(2,3))

def square(x):
    return x * x

def cube(x):
    return x * x * x
f = square
f = cube

def fxy(f, x, y):
    return f(x) + f(y)
print(f(4))
print(fxy(square, 2, 3))

def func1(x, y):
    return float(x) / float(y)

print(func1(12, 4))
print(type(func1(12, 4)))

def func2(x, y):
    return int(x) + int(y)

print(func2('2', '4'))


x = 0
y = 0

def incr(x):
    global y
    y = x + 1
    #return y

incr(5)
print(x,y)

sum = lambda x, y: x + y
print(sum(3,4))

cube = lambda x: x ** 3
print(cube(6))

x = 5
print(2 < x < 10)

print(2 < 3 < 4 < 5 < 6)

def task_3(x, y):
    return x > y
print(task_3(6, 2))
print(task_3(4, 8))

name = input("What is your name? ")
print("Hello " + name + "!")
age = input("How old are you? ")
print("So, you are " + name + " and you are " + age + " years old!")


location = input("Where are you headed? ")
print("So, you are going to" + location + "!")

#WEEK TWO

a = range(10)
z = []
for x in a:
    z.append(x)

print(z)


