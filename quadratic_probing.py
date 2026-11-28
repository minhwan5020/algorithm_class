METHOD = 'quadratic'

EMPTY=object()
DELETED=object()

class HashTable:
    def __init__(self,size=13,secondary_mod=11,offset=1):
        if size<2:raise ValueError('테이블 크기는 2 이상이어야 합니다.')
        if secondary_mod<1:raise ValueError('두 번째 나눗수는 양수여야 합니다.')
        self.slots=[EMPTY]*size
        self.secondary_mod=secondary_mod;self.offset=offset

    def positions(self,key):
        size=len(self.slots)
        initial=key%size
        for i in range(size):
            if METHOD=='linear':yield (initial+i)%size
            elif METHOD=='quadratic':yield (initial+i*i)%size
            else:yield (initial+i*(key%self.secondary_mod+self.offset))%size

    def search(self,key):
        for position in self.positions(key):
            slot=self.slots[position]
            if slot is EMPTY:return None
            if slot is not DELETED and slot==key:return position
        return None

    def insert(self,key):
        existing=self.search(key)
        if existing is not None:return existing
        for position in self.positions(key):
            if self.slots[position] is EMPTY or self.slots[position] is DELETED:
                self.slots[position]=key
                return position
        raise OverflowError('조사 가능한 위치에 빈자리가 없습니다.')

    def delete(self,key):
        position=self.search(key)
        if position is None:return False
        self.slots[position]=DELETED
        return True

    def snapshot(self):
        return ['EMPTY' if x is EMPTY else 'DELETED' if x is DELETED else x for x in self.slots]

    def rehash(self,new_size):
                                               
        other=HashTable(new_size,min(self.secondary_mod,new_size-1),self.offset)
        for value in self.slots:
            if value is not EMPTY and value is not DELETED:other.insert(value)
        self.slots=other.slots;self.secondary_mod=other.secondary_mod


if __name__ == '__main__':
    table=HashTable()
    for key in [15,28,41,67]:
        print(key,table.insert(key))
    table.delete(28)
    print('41 검색:',table.search(41))
    print(table.snapshot())
