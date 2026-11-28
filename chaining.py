class ChainingHash:
    def __init__(self,size=13):self.buckets=[[] for _ in range(size)]

    def insert(self,key):
        chain=self.buckets[key%len(self.buckets)]
        if key not in chain:chain.append(key)

    def search(self,key):
        return key in self.buckets[key%len(self.buckets)]

    def delete(self,key):
        chain=self.buckets[key%len(self.buckets)]
        if key not in chain:return False
        chain.remove(key);return True

if __name__ == '__main__':
    table=ChainingHash()
    for key in [15,28,41,67]:table.insert(key)
    print(table.buckets[2])
    table.delete(28)
    print(table.buckets[2])
    print(table.search(41))
