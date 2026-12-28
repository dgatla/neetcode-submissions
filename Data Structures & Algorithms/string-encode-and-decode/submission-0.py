class Solution:

    def encode(self, strs: List[str]) -> str:
        res = [(str(len(s)) + "#" + s) for s in strs]
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        i = 0
        res = []
        while i < len(s):
            start = i
            while s[i].isdigit():
                i += 1
            l = int(s[start:i])
            i += 1
            res.append(s[i: i + l])
            i += l
        return res