def brute_force(pattern,text):
    for start in range(len(text)-len(pattern)+1):
        j=0
        while j<len(pattern) and text[start+j]==pattern[j]:j+=1
        if j==len(pattern):return start
    return -1

if __name__ == '__main__':
    print(brute_force('soar','boboycatsoaropt'))
    print(brute_force('dog','boboycatsoaropt'))
