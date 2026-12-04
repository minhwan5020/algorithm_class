from heapq import heapify,heappop,heappush

def huffman_codes(text):
    frequency={}
    for char in text:
        if char in frequency:
            frequency[char]+=1
        else:
            frequency[char]=1
    serial=0
    heap=[]
    for char in sorted(frequency):
        heap.append((frequency[char],serial,char))
        serial+=1
    if not heap:return {}
    heapify(heap)
    while len(heap)>1:
        a,_,left=heappop(heap);b,_,right=heappop(heap)
        heappush(heap,(a+b,serial,(left,right)))
        serial+=1
    codes={}
    def visit(node,prefix):
        if isinstance(node,str):codes[node]=prefix or '0'
        else:visit(node[0],prefix+'0');visit(node[1],prefix+'1')
    visit(heap[0][2],'')
    return codes

def encode(text,codes):return ''.join(codes[char] for char in text)

def decode(bits,codes):
    reverse={code:char for char,code in codes.items()}
    result=[];current=''
    for bit in bits:
        if bit not in '01':
            return None
        current+=bit
        if current in reverse:result.append(reverse[current]);current=''
    if current:
        return None
    return ''.join(result)

if __name__ == '__main__':
    text='aaabaacdd';codes=huffman_codes(text);bits=encode(text,codes)
    print(codes)
    print(bits)
    print(decode(bits,codes))
