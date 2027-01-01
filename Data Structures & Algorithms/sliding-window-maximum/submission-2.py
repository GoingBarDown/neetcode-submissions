class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = collections.deque()
        res = []
        l = r = 0

        while r < len(nums):
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)


            if q and q[0] < l:
                q.popleft()
                

            if r-l+1 >= k:
                maxN = q[0]
                res.append(nums[maxN])
                l += 1
            r += 1
        return list(res)

        """
         nums = [1,2,1,0,4,2,6], k = 3
                 l
                   r

       l = 0
       r = 1
       q = 2
       res =  
        """


        
