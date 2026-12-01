class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        """
        use the fact that a^a = 0 and a^0 = a
        """
        res = 0
        for a in nums:
            res^=a
        return res