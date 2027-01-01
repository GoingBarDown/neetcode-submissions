class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        1. Loop through the array and find the numbers and their counts
            Hashmap: Key -> Value: Number -> Count
        2. Swap
        3. Iterate through number until k == 0
        """

        count = {}

        for n in nums:
            count[n] = 1 + count.get(n, 0)
        
        sortedA = []
        for num, cnt in count.items():
            sortedA.append([cnt, num])
        sortedA.sort()

        res = []
        while k > 0:
            res.append(sortedA.pop()[1])
            k -= 1
        return res

        
        