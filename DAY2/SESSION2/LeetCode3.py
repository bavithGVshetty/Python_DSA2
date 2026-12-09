class Solution:
    def longestSubstring(self,s):
        left=0
        maxLength=0
        hashSet=set()
        for right in range(len(s)):
            while s[right] in hashSet:
                hashSet.remove(s[left])
                left+=1
            # Add
            hashSet.add(s[right])
            maxLength=max(maxLength,right-left+1)
        return maxLength

# Sliding window 2 pointer variable size

str1="abcabcbb"
s=Solution()
print(s.longestSubstring(str1))