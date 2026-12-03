def power(base,exp):
    if exp<0:
        return None
    result=1
    while exp:
        if exp%2:result*=base
        base*=base
        exp//=2
    return result

if __name__ == '__main__':print(power(5,19))
