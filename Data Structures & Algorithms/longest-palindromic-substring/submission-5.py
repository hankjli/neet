class Solution:
    def longestPalindrome(self, s: str) -> str:
        # must consider 2 different cases
            # odd length palindrome
            # even length palindrome

        string_res = ""
        res = 0
        for i in range(len(s)):
            # first check odd length
            l = i
            r = i

            cur_string = ""
            while l >= 0 and r < len(s):
                if s[l] == s[r]:
                    if l == r:
                        cur_string = s[l]
                    else:
                        cur_string = s[l] + cur_string + s[r]
                    l -= 1
                    r += 1
                else:
                    break
                
                if len(cur_string) > res:
                    res = len(cur_string)
                    string_res = cur_string

            l = i
            r = i + 1
            cur_string = ""
            while l >= 0 and r < len(s):
                if s[l] == s[r]:
                    cur_string = s[l] + cur_string + s[r]
                    l -= 1
                    r += 1
                else:
                    break
                
                if len(cur_string) > res:
                    res = len(cur_string)
                    string_res = cur_string
            
        
        return string_res