class Solution:
    def longestPalindrome(self, s: str) -> str:
        longest_start = 0
        longest = 1

        for i in range(len(s)):
            # address odd length palindrom
            l, r = i - 1, i + 1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > longest:
                    longest_start = l
                    longest = r - l + 1
                l -= 1
                r += 1
            
            # address even length palindrom
            if i < len(s) - 1 and s[i] == s[i + 1]:
                if 2 > longest:
                    longest_start = i
                    longest = 2
                l, r = i - 1, i + 2
                while l >= 0 and r < len(s) and s[l] == s[r]:
                    if r - l + 1 > longest:
                        longest_start = l
                        longest = r - l + 1
                    l -= 1
                    r += 1
        
        return s[longest_start:longest_start + longest]