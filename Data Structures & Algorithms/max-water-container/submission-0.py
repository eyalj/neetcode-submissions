class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i, j = 0, len(heights)-1
        max_continer = 0
        while i<j:
            current_continer = min(heights[i], heights[j]) * (j-i)
            max_continer = max(current_continer,max_continer)
            if heights[i] <= heights[j]:
                i +=1
                continue
            j -= 1
        return max_continer
        