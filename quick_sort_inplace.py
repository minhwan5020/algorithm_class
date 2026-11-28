def partition(values,p,r):
    pivot=values[r]
    i=p-1
    for j in range(p,r):
        if values[j]<=pivot:
            i+=1
            values[i],values[j]=values[j],values[i]
    values[i+1],values[r]=values[r],values[i+1]
    return i+1


def quick_sort(values,p=0,r=None):
    if r is None:r=len(values)-1
    if p<r:
        q=partition(values,p,r)
        quick_sort(values,p,q-1)
        quick_sort(values,q+1,r)
    return values

if __name__ == '__main__':print(quick_sort([5,2,4,3,1]))
