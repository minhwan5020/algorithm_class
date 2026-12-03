EMPTY=None
DELETED='DELETED'

class HashTable:
    def __init__(self,size=13,secondary_mod=11,offset=1):
        self.slots=[EMPTY]*size
        self.secondary_mod=secondary_mod;self.offset=offset

    def positions(self,key):
        size=len(self.slots)
        initial=key%size
        positions=[]
        for i in range(size):
            positions.append((initial+i*(key%self.secondary_mod+self.offset))%size)
        return positions

    def search(self,key):
        for position in self.positions(key):
            slot=self.slots[position]
            if slot is EMPTY:return None
            if slot != DELETED and slot==key:return position
        return None

    def insert(self,key):
        existing=self.search(key)
        if existing is not None:return existing
        for position in self.positions(key):
            if self.slots[position] is EMPTY or self.slots[position] == DELETED:
                self.slots[position]=key
                return position
        return None

    def delete(self,key):
        position=self.search(key)
        if position is None:return False
        self.slots[position]=DELETED
        return True

    def snapshot(self):
        return ['EMPTY' if x is EMPTY else 'DELETED' if x == DELETED else x for x in self.slots]

    def rehash(self,new_size):

        other=HashTable(new_size,min(self.secondary_mod,new_size-1),self.offset)
        for value in self.slots:
            if value is not EMPTY and value != DELETED:other.insert(value)
        self.slots=other.slots;self.secondary_mod=other.secondary_mod


if __name__ == '__main__':
    table=HashTable()
    for key in [15,28,41,67]:
        print(key,table.insert(key))
    table.delete(28)
    print('41 검색:',table.search(41))
    print(table.snapshot())
