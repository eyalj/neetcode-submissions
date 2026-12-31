class Solution:
    def trap(self, height: List[int]) -> int:
        continer = 0
        n = len(height)
        max_left, max_right = [0] *n , [0]*n 
        current_max = 0
        for i in range(len(height) - 1, -1 , -1):
            current_max = max(height[i], current_max)
            max_right[i] = current_max
        current_max = 0
        for i, num in enumerate(height):
            current_max = max(num,current_max)
            max_left[i] = current_max
        for i, num in enumerate(height):
            to_add = min(max_left[i],max_right[i]) - num
            if to_add > 0:
                continer+=to_add
        return continer
