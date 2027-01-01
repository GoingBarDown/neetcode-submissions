class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        occured = set(nums)
        maxL = 0

        for n in occured:
            if (n-1) not in occured:
                length = 0
                while (n + length) in occured:
                    length += 1
                    maxL = max(maxL, length)
        return maxL

