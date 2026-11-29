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


def kruskal(vertices,edges):
    vertices=list(vertices);index={v:i for i,v in enumerate(vertices)}
    sets=DisjointSet(len(vertices));chosen=[];total=0
    for u,v,weight in sorted(edges,key=lambda edge:edge[2]):
        if sets.union(index[u],index[v]):
            chosen.append((u,v,weight));total+=weight
    if len(chosen)!=max(0,len(vertices)-1):raise ValueError('연결되지 않은 그래프입니다.')
    return total,chosen

if __name__ == '__main__':
    edges=[('A','B',1),('A','C',4),('B','C',2),('B','D',5),('C','D',3)]
    print(kruskal('ABCD',edges))
