class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        temp = temperatures
        res = [0] * len(temp)
        stk = []

        for i, t in enumerate(temp):
            while stk and stk[-1][0] < t:
                stkT, stkI = stk.pop()
                res[stkI] = i - stkI
            stk.append((t,i))
        return res




        