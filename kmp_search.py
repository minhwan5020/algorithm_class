def make_kmp_table(pattern):
    length=len(pattern)
    border=[-1]*(length+1)
    i,j=0,-1
    while i<length:
        while j>=0 and pattern[i]!=pattern[j]:j=border[j]
        i+=1;j+=1
        border[i]=j
    return border


def kmp_search(pattern,border,text):
    if not pattern:return 0
    m=i=0
    while m+i<len(text):
        if pattern[i]==text[m+i]:
            if i==len(pattern)-1:return m
            i+=1
        elif border[i]>-1:
            m=m+i-border[i]
            i=border[i]
        else:
            i=0;m+=1
    return -1

if __name__ == '__main__':
    pattern='BAABABAA'
    border=make_kmp_table(pattern)
    print(kmp_search(pattern,border,'ZZBAABABAA'))
    print(kmp_search(pattern,border,'CCCCCCCCCC'))
