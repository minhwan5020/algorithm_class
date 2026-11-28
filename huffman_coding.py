from collections import Counter
from heapq import heapify,heappop,heappush
from itertools import count

def huffman_codes(text):
    serial=count()
    heap=[(freq,next(serial),char) for char,freq in sorted(Counter(text).items())]
    if not heap:return {}
    heapify(heap)
    while len(heap)>1:
        a,_,left=heappop(heap);b,_,right=heappop(heap)
        heappush(heap,(a+b,next(serial),(left,right)))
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
        if bit not in '01':raise ValueError('비트는 0 또는 1입니다.')
        current+=bit
        if current in reverse:result.append(reverse[current]);current=''
    if current:raise ValueError('끝나지 않은 코드입니다.')
    return ''.join(result)

if __name__ == '__main__':
    text='aaabaacdd';codes=huffman_codes(text);bits=encode(text,codes)
    print(codes)
    print(bits)
    print(decode(bits,codes))
