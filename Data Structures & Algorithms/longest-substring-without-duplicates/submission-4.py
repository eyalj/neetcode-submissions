class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left, right, max_length = 0,0,0
        seen = set()
        while right < len(s):
            while s[right] in seen:
                seen.remove(s[left])
                left+=1
            seen.add(s[right])
            max_length= max(max_length,right-left +1)
            right +=1
        return max_length
            