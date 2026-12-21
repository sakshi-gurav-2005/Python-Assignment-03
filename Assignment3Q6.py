from sys import getsizeof    # module import to used getsizeof value in bytes
def Display():
    value=int(input("enter value : "))
    print(value)      # return value
    print(type(value))    # return datatype
    print(id(value))       # return memory address
    print(getsizeof(value))  # return size in bytes

Display()