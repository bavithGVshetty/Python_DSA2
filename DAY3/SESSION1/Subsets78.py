class SubsetsClass:
    def subsets(self,nums):
        result=[]
        self.ops(0,nums,[],result)
        return result
    def ops(self,index,nums,curr,result):
        # Add currect set
        result.append(curr.copy())
        for i in range(index,len(nums)):
            # Choose
            curr.append(nums[i])
            # Explore
            self.ops(i+1,nums,curr,result)
            # unchoose
            curr.pop()


# Main
nums=[1,2,3]

obj=SubsetsClass()
ans=obj.subsets(nums)
for i in ans:
    print(i)
