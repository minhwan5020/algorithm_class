def make_bct(pattern):
    return {char:index for index,char in enumerate(pattern)}

def search(pattern,text):
    if not pattern:return 0
    bct=make_bct(pattern)
    start=0
    while start<=len(text)-len(pattern):
        j=len(pattern)-1
        while j>=0 and pattern[j]==text[start+j]:j-=1
        if j<0:return start
        start+=max(1,j-bct.get(text[start+j],-1))
    return -1

if __name__ == '__main__':
    print(make_bct('BBAC'))
    print(search('BBAC','BAABBAC'))
