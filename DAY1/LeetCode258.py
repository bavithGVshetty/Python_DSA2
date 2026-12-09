class Solution:
    def addDigits(self,num):
        while num>=10:
            total=0
            while num>0:
                lastDigit=num%10
                total+=lastDigit
                num//=10
            num=total
        return num

s=Solution()
print(s.addDigits(38))