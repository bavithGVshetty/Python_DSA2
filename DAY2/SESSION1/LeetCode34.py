class Solution:
    def searchLinear(self,nums,target):
        first=-1
        last=-1

        for i in range(len(nums)):
            if nums[i]==target:
                if first==-1:
                    first=i
                last=i

        return[first,last]


# main
nums=[5,7,7,8,8,10]
target=8
s=Solution()
print(s.searchLinear(nums,target))