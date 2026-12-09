class Solution:
    def productExceptSelf(self,nums):
        n=len(nums)
        prefix=[0]*n
        suffix=[0]*n
        result=[0]*n
        # Prefix
        prefix[0]=1
        for i in range(1,n):
            prefix[i]=prefix[i-1]*nums[i-1]
        # /Suffix Array
        suffix[n-1]=1
        for i in range(n-2,-1,-1):
            suffix[i]=suffix[i+1]*nums[i+1]
        # Final Answer
        for i in range(n):
            result[i]=prefix[i]*suffix[i]
        return result

# Main
nums=[1,2,3,4]
s=Solution()
print(s.productExceptSelf(nums))