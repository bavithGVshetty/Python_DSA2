class Solution:
    def nextGreatII(self,nums):
        n=len(nums)
        # Fill all with -1
        result=[-1]*n
        stack=[]
        # Traverse array
        for i in range(2*n):
            curr=nums[i%n]
            # Find next greater
            while stack and nums[stack[-1]]<curr:
                index=stack.pop()
                result[index]=curr
            # Pushing only the first pass inndexes
            if i<n:
                stack.append(i)
            return result
# Main
nums=[1,2,1]
obj=Solution()
ansStack=obj.nextGreatII(nums)
print(ansStack)