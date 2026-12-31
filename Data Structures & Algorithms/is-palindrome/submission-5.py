class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_s =""
        for char in s:
            if char.isalnum():
                clean_s += char.lower()
        s_reversed = clean_s[::-1]
        for char, char_reversed in zip(clean_s, s_reversed):
            if char != char_reversed:
                return False
        return True 
