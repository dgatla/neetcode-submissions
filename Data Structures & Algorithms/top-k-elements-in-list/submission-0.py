class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)
        hp = []
        for n, v in c.items():
            heapq.heappush(hp, (v, n))
            if len(hp) > k:
                heapq.heappop(hp)
        return [n for _,n in hp]