def deleteOps(str1,str2):
    m=len(str1)
    n=len(str2)
    total=0
    for ch in str1:
        total+=ord(ch)
    for ch in str2:
            total+=ord(ch)

    dp=[[0]*(n+1) for _ in range(m+1)]

    for i in range(1,m+1):
        for j in range(1,n+1):
            if str1[i-1]==str2[j-1]:
                dp[i][j]=dp[i-1][j-1]+ord(str1[i-1])
            else:
                 dp[i][j]=max(
                      dp[i-1][j],
                              dp[i][j-1])

    return total-2*dp[m][n]


# Inputs
s1="sea"
s2="eat"
print(deleteOps(s1,s2))
            
                                 
