class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        maxL = 0
        duplicate = set()
        while r < len(s):
            while r < len(s) and s[r] not in duplicate:
                duplicate.add(s[r])
                maxL = max(maxL, r-l+1)
                r +=1
            duplicate.remove(s[l])
            l += 1
        return maxL

        