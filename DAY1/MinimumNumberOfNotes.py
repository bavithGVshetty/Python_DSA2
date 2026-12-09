N=int(input("Enter the N: "))
# Division modulus for 100
c100=N//100
N=N%100

c50=N//50
N=N%50

c20=N//20
N=N%20

c10=N//10
N=N%10

c5=N//5
N=N%5

c2=N//2
N=N%2

c1=N
total_notes=c1+c2+c5+c10+c20+c50+c100
# print(c1)
print(total_notes)