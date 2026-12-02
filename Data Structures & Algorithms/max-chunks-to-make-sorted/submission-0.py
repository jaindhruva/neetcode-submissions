class Solution:
    def maxChunksToSorted(self, arr: List[int]) -> int:
        count = 0
        start = -1
        maxI = 0
        for i in range(len(arr)):
            if i == arr[i] and not start:
                count += 1
                continue

            if not start:
                start = i
            maxI = max(maxI, arr[i])
            if i == maxI:
                start = -1
                count += 1
                
        
        return count
            

