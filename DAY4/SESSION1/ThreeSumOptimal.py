def threeSumOptimal(nums):
    nums.sort()
    n=len(nums)
    result=[]
    for i in range(n-2):
        # Skip first dupes
        if i>0 and nums[i]==nums[i-1]:
            continue
        left=i+1
        right=n-1
        while left<right:
            totalSum=nums[i]+nums[left]+nums[right]
            if totalSum==0:
                result.append([
                    nums[i],
                    nums[left],
                    nums[right]
                ])
                left+=1
                right-=1
                # Left dupe
                while left<right and nums[left]==nums[left-1]:
                    left=left+1
                # Right dupe
                while left<right and nums[right]==nums[right+1]:
                    right-=1
            elif totalSum<0:
                left+=1
            else:
                right-=1
    return result


# inputs
nums=[-1,0,1,2,-1,-4]
print(threeSumOptimal(nums))