# Prime Number

def primeNumber(n):
    if n<=1:
        return "Not a Prime Number"
    for i in range(2,n):
        if n%i==0:
            return "Not a Prime Number"
    return "Prime Number"
        
n=int(input())
print(primeNumber(n))