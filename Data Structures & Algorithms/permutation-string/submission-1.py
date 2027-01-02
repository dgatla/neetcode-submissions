class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        c1 = {}
        for c in s1:
            if c not in c1:
                c1[c] = 1
            else:
                c1[c] += 1
        c2 = {}
        for i in range(len(s1)):
            c2[s2[i]] = c2.get(s2[i], 0) + 1
        
        if c1 == c2:
            return True
        
        i = 0
        for j in range(len(s1), len(s2)):
            c2[s2[j]] = c2.get(s2[j], 0) + 1

            c2[s2[i]] -= 1
            if c2[s2[i]] == 0:
                del c2[s2[i]]
            i += 1
            
            if c1 == c2:
                return True
        
        return False