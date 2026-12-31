class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #map : number: count
        #switch map: count: number
        # while loop have decreasing and capture the top values until limit is reached, return array of thise values
        
        count = {}

        for n in nums:
            count[n] = 1 + count.get(n, 0)

        values = []
        for num, count in count.items():
            values.append([count, num])
        values.sort()
        
        res = []
        while k >= 1:
            res.append(values.pop()[1])
            k -= 1

        return res

        # [1,2,2,3,3,3], k = 2
        #map:num, count
        #     1: 1
        #     2: 2
        #     3: 3
        #           cnt, num
        # values = [[1,1], [2,2], [3,3]]
        # res = [[1], [2], [3]]



        
        