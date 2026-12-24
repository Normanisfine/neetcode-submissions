class MedianFinder:

    def __init__(self):
        self.small, self.large = [], [] #small is a max heap for smaller part, large is a min heap for bigger part
        

    def addNum(self, num: int) -> None:
        if self.large and num > self.large[0]:
            heapq.heappush(self.large, num)
        else:
            heapq.heappush(self.small, -1 * num)
        if len(self.large) > len(self.small) + 1:
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -1 * val)
        
        if len(self.small) > len(self.large) + 1:
            val = heapq.heappop(self.small)
            heapq.heappush(self.large, -1 * val)

    def findMedian(self) -> float:
        if len(self.large) == len(self.small) + 1:
            return self.large[0]
        if len(self.small) == len(self.large) + 1:
            return -1 * self.small[0]
        else:
            return (-1 * self.small[0] + self.large[0]) / 2
        
        