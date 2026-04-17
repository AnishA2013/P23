L1 = tuple()
L2 = tuple()


print("This program will calculate the product of two tuples of integers.")

t1 = eval(input("Enter the first tuple with integers seperated by commas: "))
t2 = eval(input("Enter the second tuple with integers seperated by commas: "))
factor = int(input("Enter the factor to multiply the tuples by: "))

tup1 = tuple(t1)
tup2 = tuple(t2)

def tupx(tup, factor):
    result = ()
    for i in range(len(tup)):
        p = tup[i] * factor
        result = result + (p,)
    return result

L1 = tupx(tup1, factor)
L2 = tupx(tup2, factor)
print("The product of the first tuple from", tup1, "is: ", L1)
print("The product of the second tuple from", tup2, "is: ", L2)