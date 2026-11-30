# Heapq is used to apply Min heap we can use negative to apply Max heap

# Applications of Heap ( Complete Binary Tree )
#   1.Priority Queue, Heapsort
#   2.Top K، Kth Largest
#   3.Graph algorithm (Prim's, Dijkstra's, and A* search)
#   4.Resource allocation
#   5.Job scheduling ...



from heapq import heapify, heappush, heappop

heap = []
heapify(heap) 

heappush(heap, 10)
heappush(heap, 30)
heappush(heap, 20)
heappush(heap, 400)

print("Head value of heap : "+str(heap[0]))

print("The heap elements : ")
for i in heap:
    print(i, end = ' ')
print("\n")

element = heappop(heap)

print("The heap elements : ")
for i in heap:
    print(i, end = ' ')


# from queue import PriorityQueue 
# q = PriorityQueue() 

# q.put(10)
# q.put(20) 
# q.put(5) 

# print(q.get()) 
# print(q.get()) 

# print('Items in queue :', q.qsize()) 
# print('Is queue empty :', q.empty()) 
# print('Is queue full :', q.full())
