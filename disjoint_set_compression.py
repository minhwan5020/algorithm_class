class DisjointSet:
    def __init__(self,size):
        self.parent=list(range(size));self.rank=[0]*size

    def find(self,x):
        root=x
        while root!=self.parent[root]:root=self.parent[root]
        while x!=root:
            parent=self.parent[x];self.parent[x]=root;x=parent
        return root

    def union(self,x,y):
        x,y=self.find(x),self.find(y)
        if x==y:return False
        if self.rank[x]<self.rank[y]:x,y=y,x
        self.parent[y]=x
        if self.rank[x]==self.rank[y]:self.rank[x]+=1
        return True


if __name__ == '__main__':
    sets=DisjointSet(5)
    for u,v in [(0,1),(2,3),(1,3)]:sets.union(u,v)
    print(sets.find(0)==sets.find(3))
    print(sets.find(0)==sets.find(4))
