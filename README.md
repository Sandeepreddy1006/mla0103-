#bfs
Algorithm DFS(Node)

1. If Node is not in Visited:
      a. Print Node.
      b. Add Node to Visited.
2. For each Neighbor of Node:
      a. Call DFS(Neighbor).
3. End.

#dfs stack
Algorithm DFS_Stack(Start)

1. Create an empty Visited list.
2. Create a Stack.
3. Push Start into Stack.
4. While Stack is not empty:
      a. Pop the top node.
      b. If node is not in Visited:
            i. Print node.
            ii. Add node to Visited.
            iii. Push all adjacent nodes (in reverse order) into Stack.
5. End While.
6. Stop.
#BFS Using Numbers – Pseudocode

Algorithm BFS(Start)

1. Create an empty Visited list.
2. Create an empty Queue.
3. Add Start to Visited.
4. Enqueue Start into Queue.
5. While Queue is not empty:
      a. Dequeue the front node.
      b. Print the node.
      c. For each adjacent node:
            i. If the node is not in Visited:
                  - Add node to Visited.
                  - Enqueue node into Queue.
6. End While.
7. Stop.

#DFS Using Numbers (Recursive) – Pseudocode

Algorithm DFS(Node)

1. If Node is not in Visited:
      a. Print Node.
      b. Add Node to Visited.
2. For each Neighbor of Node:
      a. Call DFS(Neighbor).
3. End.
Main Program


Start
Create Graph.
Create an empty Visited list.
Print "DFS Traversal".
Call DFS(Start Node = 1).
Stop.




