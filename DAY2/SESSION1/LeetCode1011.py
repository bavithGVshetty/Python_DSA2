class Solution:
    def shipWithinDays(self,weights,days):
        low=max(weights)
        high=sum(weights)
        while low<high:
            mid=low+(high-low)//2
            cw=0
            rd=1
            for w in weights:
                if cw+w>mid:
                    rd+=1
                    cw=0
                cw+=w
            if rd<=days:
                high=mid
            else:
                low=mid+1
        return low