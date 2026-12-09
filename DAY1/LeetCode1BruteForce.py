# List+Hash Table
class Solution:
    def twoSum(self,nums,target):
        n=len(nums)
        for i in range(n):
            for j in range(n):
                if nums[i]+nums[j]==target:
                    return[i,j]
# Main
nums=[2,7,11,15]
target=9
s=Solution()
print(s.twoSum(nums,target))

# TC:0(n*n)
# SC:0(1)