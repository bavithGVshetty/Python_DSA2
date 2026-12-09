def longestRenewalWindow(days,k):
    left=0
    maxLength=0
    for right in range(len(days)):
        if days[right]-days[left]>k:
            left+=1
        maxLength=max(maxLength,right-left+1)
    return maxLength

# Main
days=[1,3,5,7,9]
k=4
print("Longest Window: ",longestRenewalWindow(days,k))