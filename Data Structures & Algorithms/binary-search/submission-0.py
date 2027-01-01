class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right ,current  = 0, len(nums), int(len(nums)/2)
        while left != right:
            current = int((right - left)/2 + left)
            if nums[current] == target :
                return current
            if nums[current]>target:
                right = current
            else:
                left = current +1
        return -1

