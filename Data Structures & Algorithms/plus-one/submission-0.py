class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        # work from right to left?
        i = len(digits) - 1
        while i >= 0:
            digits[i] = (digits[i] + 1) % 10
            if digits[i] == 0:
                i -= 1
            else:
                break
        if digits[0] == 0:
            digits.insert(0, 1)
        return digits
        