class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        map = {}
        res = 0
        maxF = 0
        l = 0
        
        for r in range(len(s)):
            map[s[r]] = 1 + map.get(s[r], 0)
            maxF = max(maxF, map[s[r]])
            while (r-l+1) - maxF > k:
                map[s[l]] -= 1
                l += 1
            res = max(res, r-l+1)
        return res