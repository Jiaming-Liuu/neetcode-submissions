class Solution:
    def hammingWeight(self, n: int) -> int:
        bit = bin(n)
        result = 0

        for i in range(2, len(bit)):
            if bit[i] == '1':
                result += 1
                
        return result