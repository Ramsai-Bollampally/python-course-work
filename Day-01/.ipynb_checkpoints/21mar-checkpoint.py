# n = int(input("enter a number"))
# res = 1
# for i in range(2,n+1):
#     res = res * i
#     print(res)
# import math
# n = int(input())
# res = math.factorial(n)
# print(res)
# a = int(input())
# b = int(input())
# small = min(a,b)
# for i in range (1,small+1):
#     if(a%i == 0 and b%i == 0):
#         gcd = i
# print(gcd)

# a = int(input())
# b = int(input())
# gcd = math.gcd(a,b)
# print(gcd)
# a = int(input("enter a"))
# b = int(input("enter b"))
# res = max(a,b)
# while (res <= a*b):
#     if(res % a == 0 and res % b == 0):
#         break
#     res = res +1
#     print(res)
# import math
# a = int(input("enter a"))
# b = int(input("enter b"))
# gcd = math.gcd(a,b)
# lcm = (a*b)/gcd
# print(lcm)
#fibonacci series
n = int(input("enter a number"))
if n == 0:
    print(1)
elif n == 1:
    print((1, 1))
else:
    print(1, 1 , end = "")
    a = 1
    b = 1
    for i in range(2 , n+1):
        c = a + b
        print(c, end = " ")
        a = b
        b = c
