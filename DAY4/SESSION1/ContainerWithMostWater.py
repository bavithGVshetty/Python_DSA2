class Solution:
    def maxWater(self,heights):
        left=0
        right=len(heights)-1
        maxArea=0
        while left<right:
            width=right-left
            height=min(heights[left],heights[right])
            area=width*height
            maxArea=max(maxArea,area)
            if heights[left]<heights[right]:
                left+=1
            else:
                right-=1

        return maxArea
# Inputs
heights=[10,8,12,7,6]
s=Solution()
print(s.maxWater(heights))