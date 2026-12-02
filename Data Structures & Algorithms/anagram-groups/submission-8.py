class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        anagrams = {}
        
        for string in strs:
            counts = [0] * 26

            for char in string:
                idx = ord(char) - ord("a")
                counts[idx] += 1
            
            counts = tuple(counts)

            if counts in anagrams:
                anagrams[counts].append(string)
            else:
                anagrams[counts] = [string]
        
        res = []
        for group in anagrams.values():
            res.append(group)
        
        return res