class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        dnaMap = defaultdict(int)
        l = 0
        r = 9
        res = set()

        while r < len(s):
            dna = s[l:r+1]
            dnaMap[dna] += 1
            if dnaMap[dna] > 1:
                res.add(dna)
            l +=1
            r += 1
        
        return list(res)

