class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = defaultdict(int)
        for i in nums:
            d[i] += 1
        
        heap = []

        for key in d.keys():
            heapq.heappush(heap,(d[key], key))

            if len(heap) > k:
                heapq.heappop(heap)
        ans = []
        for i in heap:
            ans.append(i[1])
        return ans