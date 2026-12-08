class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lastIndexMap = {}
        for i,c in enumerate(s):
            lastIndexMap[c] = i
        
        i = l = r = 0
        res = []
        while i<len(s):
            r = max(r, lastIndexMap[s[i]])
            if i == r:
                res.append(r-l+1)
                l = r+1
            i+=1
        
        return res
