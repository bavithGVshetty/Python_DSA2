def minCost(costs):
    n=len(costs)
    dp=[0]*(n+1)
    dp[0]=0
    dp[1]=0
    for i in range(2,n+1):
        oneStep=dp[i-1]+costs[i-1]
        twoStep=dp[i-2]+costs[i-2]
        dp[i]=min(oneStep,twoStep)
    
    return dp[n]