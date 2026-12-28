class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        suffix = [num for num in nums]
        for i in range(len(nums) - 2, -1, -1):
            suffix[i] = suffix[i + 1] * nums[i]
        suffix.append(1)
        pref = 1
        ans = []
        for i in range(len(nums)):
            ans.append(pref * suffix[i + 1])
            pref *= nums[i]
        return ans
