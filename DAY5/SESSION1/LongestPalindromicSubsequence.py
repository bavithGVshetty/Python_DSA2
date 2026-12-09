def longestPalindromicSub(str):
    rev=str[::-1]
    n=len(str)
    dp=[[0]*(n+1) for _ in range(n+1)]
    # LCS DP
    for i in range(1,n+1):
        for j in range(1,n+1):
            if str[i-1]==rev[j-1]:
                dp[i][j]=1+dp[i-1][j-1]
            else:
                dp[i][j]=max(
                    # Top
                    dp[i-1][j],
                    # Left
                    dp[i][j-1]
                )
    return dp[n][n]

# Inputs
str="bbbab"
print(longestPalindromicSub(str))