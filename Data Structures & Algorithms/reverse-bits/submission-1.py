class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0
        for i in range(32):
            bit = (n >> i) & 1           # extract i-th bit
            result += (bit << (31 - i))  # insert the bit into result at 31 - i index
        return result
        