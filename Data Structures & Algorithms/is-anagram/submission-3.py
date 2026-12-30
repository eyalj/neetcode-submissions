class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(t)!=len(s)):
            return False
        charcters_in_s = {}
        charcters_in_t={}
        for char in s:
            charcters_in_s[char] = charcters_in_s.get(char,0) + 1
        for char in t:
            charcters_in_t[char] = charcters_in_t.get(char,0) + 1
        if len(charcters_in_s) != len(charcters_in_s):
            return False;
        for char in charcters_in_t:
            if charcters_in_t[char] != charcters_in_s.get(char,0):
                return False;
        return True;