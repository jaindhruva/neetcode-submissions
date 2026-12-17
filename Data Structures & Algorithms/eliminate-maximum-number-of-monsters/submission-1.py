class Solution:
    def eliminateMaximum(self, dist: List[int], speed: List[int]) -> int:
        min_heap = []
        for i in range(len(dist)):
            time = dist[i]/speed[i]
            heapq.heappush(min_heap, time)

        time = 0
        while min_heap and time < min_heap[0]:
            heapq.heappop(min_heap)
            time += 1
        
        return time 