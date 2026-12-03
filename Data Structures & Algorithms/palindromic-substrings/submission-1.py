class Solution:
    def countSubstrings(self, s: str) -> int:

        # still 2 cases, check for both even/odd length palindromes
        
        res = 0
        for i in range(len(s)):
            
            l = i
            r = i
            while l >= 0 and r < len(s):
                if s[l] == s[r]:
                    res += 1
                    l -= 1
                    r += 1
                else:
                    break
            
            l = i
            r = i + 1
            while l >= 0 and r < len(s):
                if s[l] == s[r]:
                    res += 1
                    l -= 1
                    r += 1
                else:
                    break
        
        return res