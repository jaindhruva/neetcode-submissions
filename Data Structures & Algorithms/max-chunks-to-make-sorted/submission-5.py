class Solution:
    def maxChunksToSorted(self, arr: List[int]) -> int:
        count = 0
        maxI = -1
        for i in range(len(arr)):

            maxI = max(maxI, arr[i])
            if i == maxI:
                count += 1

        return count