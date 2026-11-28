def bubble_sort_early_exit(values):
    for last in range(len(values)-1,0,-1):
        ordered=True
        for i in range(last):
            if values[i]>values[i+1]:
                values[i],values[i+1]=values[i+1],values[i]
                ordered=False
        if ordered:break
    return values

if __name__ == '__main__':print(bubble_sort_early_exit([1,2,3,4,5]))
