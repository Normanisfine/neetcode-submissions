class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        # return sorted(count, key = count.get, reverse=True)[:k]
        heap = []
        for key, value in count.items():
            heapq.heappush(heap, (value, key))
            if len(heap) > k:
                heapq.heappop(heap)
        
        out = []
        for value, key in heap:
            out.append(key)
        return out        