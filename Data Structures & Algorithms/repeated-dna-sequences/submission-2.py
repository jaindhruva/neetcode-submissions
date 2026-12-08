class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        dnaMap = defaultdict(int)
        l = r = 0
        res = set()

        while r < len(s):
            if r - l + 1 < 10:
                r += 1
            else:
                dna = s[l:r+1]
                dnaMap[dna] += 1
                if dnaMap[dna] > 1:
                    res.add(dna)
                l +=1
                r += 1
        
        return list(res)

