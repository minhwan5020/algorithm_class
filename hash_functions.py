import math

def division_hash(key,size):return key%size

def multiplication_hash(key,size,constant=0.61880339887):
    return math.floor(size*((key*constant)%1))

def digits_folding(key,size):
    return sum(ord(char) for char in key)%size

if __name__ == '__main__':
    print(division_hash(1025390,1601))
    print(multiplication_hash(1025390,65536))
    print(sum(map(ord,'Hello')))
    print(digits_folding('Hello',13))
