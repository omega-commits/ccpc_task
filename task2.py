#To print a given arithmetic series and to print the sum of all the even numbers in the series
a=int(input("enter the first number of the series: "))
b=int(input("enter the last number of the series: "))
c=int(input("enter the comman difference: "))
sum1=[]
for i in range(a,b+1,c):
    print(i,end=",")
    if i%2==0:
        sum1.append(i)
        
print("\nsum of even numbers in the series is:",sum(sum1))
