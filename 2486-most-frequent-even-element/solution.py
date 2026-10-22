class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        evens = []
        for num in nums:
            if num % 2 == 0:
                evens.append(num)
        
        if len(evens) == 0:
            return -1
        
        counts = Counter(evens)
        return max(counts, key=lambda x: (counts[x], -x))
        
