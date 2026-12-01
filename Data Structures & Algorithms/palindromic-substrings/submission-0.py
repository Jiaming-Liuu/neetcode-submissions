class Solution:
    def countSubstrings(self, s: str) -> int:
        result = 0

        for i in range(len(s)):
            result += 1

            # find odd length palindromes
            l, r = i - 1, i + 1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                result += 1
                l -= 1
                r += 1
            
            # find even length palindromes
            if i < len(s) - 1 and s[i] == s[i + 1]:
                result += 1
                l, r = i - 1, i + 2
                while l >= 0 and r < len(s) and s[l] == s[r]:
                    result += 1
                    l -= 1
                    r += 1
        
        return result