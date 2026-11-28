def selection_sort(values):
    for last in range(len(values)-1,0,-1):
        largest=0
        for i in range(1,last+1):
            if values[i]>values[largest]:largest=i
        values[largest],values[last]=values[last],values[largest]
    return values

if __name__ == '__main__':print(selection_sort([5,2,4,3,1]))
