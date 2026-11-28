def insertion_sort(values):
    for i in range(1,len(values)):
        newitem=values[i]
        j=i-1
        while j>=0 and newitem<values[j]:
            values[j+1]=values[j]
            j-=1
        values[j+1]=newitem
    return values

if __name__ == '__main__':print(insertion_sort([5,2,4,3,1]))
