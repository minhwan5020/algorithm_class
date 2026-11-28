def merge(left,right):
    result=[]
    i=j=0
    while i<len(left) and j<len(right):
        if left[i]<=right[j]:
            result.append(left[i]);i+=1
        else:
            result.append(right[j]);j+=1
    return result+left[i:]+right[j:]

def merge_sort(values):
    if len(values)<=1:return list(values)
    middle=len(values)//2
    return merge(merge_sort(values[:middle]),merge_sort(values[middle:]))


if __name__ == '__main__':print(merge_sort([5,2,4,3,1]))
