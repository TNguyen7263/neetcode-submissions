class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxWater = -1
        left = 0
        right = len(heights) - 1

        while left < right:
            lvalue = heights[left]
            rvalue = heights[right]
            area = min(lvalue, rvalue) * (right-left)
            maxWater = max(maxWater, area)
            if lvalue < rvalue:
                left +=1
            else:
                right -= 1
        
        return maxWater

                
