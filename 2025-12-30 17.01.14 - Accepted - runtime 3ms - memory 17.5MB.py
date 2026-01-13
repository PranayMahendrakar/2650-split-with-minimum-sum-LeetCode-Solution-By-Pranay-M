class Solution:
    def splitNum(self, num: int) -> int:
        # Sort digits in ascending order
        digits = sorted(str(num))
        
        # Alternate digits between two numbers to minimize sum
        num1 = ""
        num2 = ""
        
        for i, d in enumerate(digits):
            if i % 2 == 0:
                num1 += d
            else:
                num2 += d
        
        return int(num1 or "0") + int(num2 or "0")