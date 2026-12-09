class Solution:
    def countDigits(self,num):
        count=0
        original=num
        while num>0:
            digit=num%10
            if original%digit==0:
                count+=1

            num=num//10
        return count
