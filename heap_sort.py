def percolate_down(values,index,size):
    while 2*index+1<size:
        child=2*index+1
        if child+1<size and values[child+1]>values[child]:child+=1
        if values[index]>=values[child]:break
        values[index],values[child]=values[child],values[index]
        index=child

def heap_sort(values):
    for index in range(len(values)//2-1,-1,-1):percolate_down(values,index,len(values))
    for end in range(len(values)-1,0,-1):
        values[0],values[end]=values[end],values[0]
        percolate_down(values,0,end)
    return values

if __name__ == '__main__':print(heap_sort([4,2,8,7,3,3,5,1,9]))
