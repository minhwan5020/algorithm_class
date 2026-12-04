from heapq import heappop,heappush

def weighted_graph(edges,undirected=True):
    graph={}
    for u,v,weight in edges:
        graph.setdefault(u,[]).append((v,weight));graph.setdefault(v,[])
        if undirected:graph[v].append((u,weight))
    return graph


def prim(graph,start):
    if start not in graph:
        return None
    serial=0;heap=[(0,serial,None,start)];visited=set();edges=[];total=0
    while heap and len(visited)<len(graph):
        weight,_,parent,u=heappop(heap)
        if u in visited:continue
        visited.add(u);total+=weight
        if parent is not None:edges.append((parent,u,weight))
        for v,w in graph[u]:
            if v not in visited:
                serial+=1
                heappush(heap,(w,serial,u,v))
    if len(visited)!=len(graph):
        return None
    return total,edges

if __name__ == '__main__':
    print(prim(weighted_graph([('A','B',1),('A','C',4),('B','C',2),('B','D',5),('C','D',3)]),'A'))
