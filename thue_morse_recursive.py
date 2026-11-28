def thue_morse(index):
    if index<0:raise ValueError('인덱스는 0 이상입니다.')
    if index==0:return 0
    value=thue_morse(index//2)
    return value if index%2==0 else 1-value

if __name__ == '__main__':print([thue_morse(i) for i in range(16)])
