class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i = 0
        ans = 0
        curr = {}
        for j in range(len(s)):
            if s[j] in curr and curr[s[j]] >= i:
                i = curr[s[j]] + 1
            curr[s[j]] = j
            ans = max(ans, j - i + 1)
        return ans