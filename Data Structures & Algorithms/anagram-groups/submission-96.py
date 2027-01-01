class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        """
        1. loop through each string
        2. For each string, compute the number of chars in arr size 26 and add to map
        3. return a List of Lists for each string with equiv. character counts
        """
        res = defaultdict(list)

        for s in strs:
            sArr = [0] * 26
            for c in s:
                charNum = ord(c) - ord('a')
                sArr[charNum] += 1
            res[tuple(sArr)].append(s)
        return list(res.values())