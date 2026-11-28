def build_suffix_table(pattern):
    m=len(pattern)
    if m==0:return []
    suffix=[0]*m
    suffix[m-1]=m
    g=m-1;f=0
    for i in range(m-2,-1,-1):
        if i>g and suffix[i+m-1-f]<i-g:
            suffix[i]=suffix[i+m-1-f]
        else:
            if i<g:g=i
            f=i
            while g>=0 and pattern[g]==pattern[g+m-1-f]:g-=1
            suffix[i]=f-g
    return suffix

def build_good_suffix_table(pattern):
    m=len(pattern)
    suffix=build_suffix_table(pattern)
    shift=[m]*m
    j=0
    for i in range(m-1,-1,-1):
        if suffix[i]==i+1:
            while j<m-1-i:
                if shift[j]==m:shift[j]=m-1-i
                j+=1
    for i in range(m-1):shift[m-1-suffix[i]]=m-1-i
    return shift


def boyer_moore(pattern,text):
    if not pattern:return 0
    bct={char:index for index,char in enumerate(pattern)}
    gst=build_good_suffix_table(pattern)
    start=0
    while start<=len(text)-len(pattern):
        j=len(pattern)-1
        while j>=0 and pattern[j]==text[start+j]:j-=1
        if j<0:return start
        start+=max(gst[j],j-bct.get(text[start+j],-1))
    return -1

if __name__ == '__main__':
    print(boyer_moore('GCAGAGAG','BAAABQACCB AAAGCAGAGAG'))
    print(boyer_moore('ABC','ZZZZ'))
