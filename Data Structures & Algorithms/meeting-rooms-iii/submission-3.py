class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        meetings.sort(key=lambda x: x[0])
        usedHeap = [] # ending time, then index
        freeHeap = [i for i in range(n)] # index enough
        count = [0 for _ in range(n)]
        heapq.heapify(usedHeap)
        heapq.heapify(freeHeap)
        for meeting in meetings:
            while usedHeap and usedHeap[0][0] <= meeting[0]:
                _, index = heapq.heappop(usedHeap)
                heapq.heappush(freeHeap, index)
            if freeHeap:
                index = heapq.heappop(freeHeap)
                count[index] += 1
                heapq.heappush(usedHeap, (meeting[1], index))
            else:
                endtime, index = heapq.heappop(usedHeap)
                count[index] += 1
                delta = meeting[1] - meeting[0]
                heapq.heappush(usedHeap, (endtime + delta, index))
        return count.index(max(count))