class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        for k in range(0, 31, 1):
            if n & (1 << k):
                count += 1
        return count