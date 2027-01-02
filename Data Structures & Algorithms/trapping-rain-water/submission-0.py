class Solution:
    def trap(self, height: List[int]) -> int:
        prefix = 0
        suffix = [0 for _ in range(len(height))]
        suffix[-1] = height[-1]
        for i in range(len(height) - 2, -1, -1):
            suffix[i] = max(suffix[i + 1], height[i])
        
        ans = 0

        for i in range(len(height)):
            prefix = max(prefix, height[i])

            ans += min(prefix, suffix[i]) - height[i]
        
        return ans