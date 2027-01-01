class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        max_length = 0
        for num in seen:
            if num - 1 not in seen:
                i = num
                count = 0
                while i in seen:
                    count +=1
                    i+=1
                max_length = max(count,max_length)
        return max_length
