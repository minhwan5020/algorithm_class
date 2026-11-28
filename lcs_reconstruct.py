def make_lcs_table(x,y):
    table=[[0]*(len(y)+1) for _ in range(len(x)+1)]
    for i in range(1,len(x)+1):
        for j in range(1,len(y)+1):
            if x[i-1]==y[j-1]:table[i][j]=table[i-1][j-1]+1
            else:table[i][j]=max(table[i-1][j],table[i][j-1])
    return table


def lcs_string(x,y):
    table=make_lcs_table(x,y)
    i,j=len(x),len(y)
    result=[]
    while i>0 and j>0:
        if x[i-1]==y[j-1]:
            result.append(x[i-1]);i-=1;j-=1
        elif table[i-1][j]>table[i][j-1]:i-=1
        else:j-=1
    return ''.join(reversed(result))

if __name__ == '__main__':print(lcs_string('GOOD MORNING.','GUTEN MORGEN.'))
