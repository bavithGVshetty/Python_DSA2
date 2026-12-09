class Solution:
    def twoSum(nums,target):
        seen={}
        n=len(nums)
        for i in range(n):
            diff=target-nums[i]
            if diff in seen:
                return [seen[diff],i]
            seen[nums[i]]=i

# Main
nums=[7,15,11,2]
target=9
print(Solution.twoSum(nums,target))