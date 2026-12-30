class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxWater, left, right = 0, 0, len(heights) - 1
        height = 0

        while left < right:
            if heights[left] <= height:
                left += 1
            elif heights[right] <= height:
                right -= 1
            else:
                height = heights[left] if heights[left] < heights[right] else heights[right]
                maxWater = max(maxWater, height *(right-left))
            
        
        return maxWater

                
