def bestTime(prices):
    minPrice=prices[0]
    maxProfit=0
    for i in range(1,len(prices)):
        currPrice=prices[i]
        # Selling today
        profit=currPrice-minPrice
        # Maximum profit
        maxProfit=max(maxProfit,profit)
        # Buy price
        minPrice=min(minPrice,currPrice)

    return maxProfit