from collections import defaultdict
class Solution:
    def maxEqualRowsAfterFlips(self, matrix: List[List[int]]) -> int:
        map = defaultdict(int)
        res = 0
        for row in matrix:
            key = str([row[0] ^ value for value in row])
            map[key] += 1
            res = max(res, map[key])

        # print(map)
        return res