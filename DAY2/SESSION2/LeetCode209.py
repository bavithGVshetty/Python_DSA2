class Solution:
    def permutationInString(self,s1,s2):
        n1=len(s1)
        n2=len(s2)
        if n1>n2:
            return False
        s1count=[0]*26
        windowCount=[0]*26
        for i in range(n1):
            s1count[ord(s1[i])-ord('a')]+=1
            windowCount[ord(s2[i])-ord('a')]+=1
        # First Window
        if s1count==windowCount:
            return True
        # Slide the window
        for right in range(n1,n2):
            windowCount[ord(s2[right])-ord('a')]+=1
            left=right-n1
            windowCount[ord(s2[left])-ord('a')]-=1
            if s1count==windowCount:
                return True
        return False


# Main
s1="ab"
s2="eidbooo"
s=Solution()
print(s.permutationInString(s1,s2))