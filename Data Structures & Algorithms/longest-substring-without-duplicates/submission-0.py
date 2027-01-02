class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i = 0
        ans = 0
        curr = set()
        for j in range(len(s)):
            while s[j] in curr:
                curr.remove(s[i])
                i += 1
            curr.add(s[j])
            ans = max(ans, j - i + 1)
        
        return ans