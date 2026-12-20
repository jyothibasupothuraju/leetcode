class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        s = 0
        for i in range(k):
            s = s + arr[i]

        count = 0
        if s >= threshold * k:
            count = count + 1

        for i in range(k, len(arr)):
            s = s + arr[i] - arr[i - k]
            if s >= threshold * k:
                count = count + 1
        return count
        
