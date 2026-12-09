# Leetocde 704
class Solution:
    def searchBinary(self,nums,target):
        def findFirstIndex():
            low=0
            high=len(nums)-1
            ans=-1
            while low<=high:
                mid=(low+high)//2

                if nums[mid]==target:
                    ans=mid
                    high=mid-1
                elif nums[mid]<target:
                    low=mid+1
                else:
                    high=mid-1
            return ans

        def findLastIndex():
            low=0;
            high=len(nums)-1
            ans=-1

            while low<=high:
                mid=(low+high)//2
                if nums[mid]==target:
                    ans=mid
                    low=mid+1
                elif nums[mid]<target:
                    low=mid+1
                else:
                    high=mid-1

            return ans

        return [findFirstIndex(),findLastIndex()]



nums=[5,7,7,8,8,10]
target=8
s=Solution()
print(s.searchBinary(nums,target))