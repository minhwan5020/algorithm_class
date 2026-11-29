from heapq import heappop,heappush
from itertools import count

def weighted_graph(edges,undirected=True):
    graph={}
    for u,v,weight in edges:
        graph.setdefault(u,[]).append((v,weight));graph.setdefault(v,[])
        if undirected:graph[v].append((u,weight))
    return graph


def dijkstra(graph,start):
    if start not in graph:raise ValueError('시작 정점이 없습니다.')
    if any(weight<0 for neighbors in graph.values() for _,weight in neighbors):
        raise ValueError('Dijkstra는 음수 간선을 허용하지 않습니다.')
    distance={v:float('inf') for v in graph};previous={v:None for v in graph}
    distance[start]=0;serial=count();heap=[(0,next(serial),start)]
    while heap:
        cost,_,u=heappop(heap)
        if cost!=distance[u]:continue
        for v,weight in graph[u]:
            candidate=cost+weight
            if candidate<distance[v]:
                distance[v]=candidate;previous[v]=u
                heappush(heap,(candidate,next(serial),v))
    return distance,previous

def restore_path(previous,start,target):
    result=[];node=target
    while node is not None:
        result.append(node)
        if node==start:return list(reversed(result))
        node=previous[node]
    return []

if __name__ == '__main__':
    graph=weighted_graph([('A','B',1),('A','C',4),('B','C',2),('B','D',5),('C','D',3)],undirected=False)
    distances,previous=dijkstra(graph,'A')
    print(distances)
    print(restore_path(previous,'A','D'))
