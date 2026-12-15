class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-s for s in stones]
        heapq.heapify(heap)

        while len(heap) > 1:
            s1 = heapq.heappop(heap)
            s2 = heapq.heappop(heap)
            new = -abs(s1-s2)
            if new !=0:
                heapq.heappush(heap, new)
        heapq.heappush(heap, 0)
        return -heap[0]
        