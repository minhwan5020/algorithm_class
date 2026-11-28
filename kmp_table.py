def make_kmp_table(pattern):
    length=len(pattern)
    border=[-1]*(length+1)
    i,j=0,-1
    while i<length:
        while j>=0 and pattern[i]!=pattern[j]:j=border[j]
        i+=1;j+=1
        border[i]=j
    return border


if __name__ == '__main__':print(make_kmp_table('BAABABAA'))
