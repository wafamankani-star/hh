graph={'A':['B','E','F'],'B':['A','F'],'E':['A'],'F':['A','B']}
print("bfs traversal")
print("given graph",graph)

from queue import Queue
def BFS(input_graph,source):
    Q=Queue()
    visited_list=list()
    Q.put(source)
    visited_list.append(source)
    while not Q.empty():
        vertex=Q.get()
        print(vertex,end=" ")
        for u in input_graph[vertex]:
            if u not in visited_list:
                Q.put(u)
                visited_list.append(u)
BFS(graph,"A")