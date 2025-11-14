#this is to demonstrate functional programming

from functools import reduce


def arg(func):
    aaa = func("function passed as arg")
    print(aaa)

def pure_func(List):
    New = []
    for i in List:
        New.append(i**2)
    return New

def shout(text):
    return text.upper()

def Sum(A, b, c, count):
    if c <= b:
        return count
    count += A[b]
    count = Sum(A, b + 1, c, count)
    return count

def whisper(text):
    return text.lower()

#passing arguments as functions
arg(whisper)
arg(shout)

#recursion example
A = [1, 2, 3, 4, 6]
count = 0
c = len(A)
print(Sum(A, 0, c, count))

#map usage and lambda
results = map(lambda x: Sum(A, 0, c, count), A)
results = list(results)
print(results)
for result in results:
    print(result, end=" ")

#demonstrating a pure function
Mod_List = pure_func(A)

print("Original List:", A)
print("Modified List:", Mod_List)

#lambda example
cube = lambda x: x*x*x
print("\nCube of 7:", cube(7))
is_even = [x for x in A if x % 2 == 0]
print("Even Numbers:", is_even)

