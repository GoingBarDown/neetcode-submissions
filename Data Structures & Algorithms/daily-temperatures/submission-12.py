class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        temp = temperatures
        stack = []
        res = [0] * len(temp)

        for i, t in enumerate(temp):
            while stack and stack[-1][1] < t:
                index, temp = stack.pop()
                res[index] = i - index
            stack.append((i,t))
        return res

        """
         temperatures = [30,38,30,36,35,40,28]
                        3, 36
        stack = (1, 38), (2, 30)
        ind =
        t =
         res = []
        """        