def fib(n,dp):
    if(n <= 1):
        return n
    
    if(dp[n] != -1):
        return dp[n]
    
    dp[n] = fib(n-1,dp) + fib(n-2,dp)
    return dp[n]


number  = int(input("Enter a number : "))
if(number < 0):
    print("Number should be positive or 0")
else:
    dp = [-1] * (number + 1)
    print(fib(number,dp))



