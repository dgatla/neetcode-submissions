class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = set()
        s = sorted(nums)
        i = 0

        while i < len(nums):
            j, k = i + 1, len(nums) - 1
            while j < k:
                res = s[i] + s[j] + s[k]
                if res > 0:
                    k -= 1
                elif res < 0:
                    j += 1
                else:
                    ans.add((s[i], s[j], s[k]))
                    j += 1
                    k -= 1
            i += 1
        return [l for l in ans]
            