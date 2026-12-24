# Accept an integer and calculate the product of all its digits.
# Explanation: Extract every digit and multiply it into a variable initialized to 1. Handle zero separately.
# n = int(input())
# count = 1
# while n!=0:
#     digit = n%10
    
#     count = count*digit
#     n = n//10
# print(count)

# Accept a number and check whether it is a strong number. A strong number is equal to the sum of the factorials of its digits.
# Explanation: Extract each digit, calculate its factorial using an inner loop, and add the factorials. Compare the final sum with the original number.
# n = int(input())
# temp = n
# summ = 0
# while n!=0:
#     fact = 1
#     digit = n%10
#     for i in range(1, digit+1):
#         fact = fact*i
#         # print(digit)
#     summ+=fact
# if summ == temp:
#     print("strong number")
# else:
#     print("not a strong number")

# Accept an integer N and print all numbers from N to 1 using a loop.
# Explanation: Start from N and decrease the value by 1 in each iteration until it reaches 1.
# n = int(input())
# for i in range(n-1,0,-1):
#     print(i)

# Accept N and calculate the sum of even numbers and odd numbers separately between 1 and N.
# Explanation: Use a loop to visit every number. Check divisibility by 2 and update the corresponding sum.
# n = int(input())
# even_summ = 0
# odd_summ = 0
# for i in range(1, n+1):
#     if i%2 == 0:
#         even_summ+=i 
#     else:
#         odd_summ+=i
# print(even_summ,odd_summ) 

# Accept a number N and print its multiplication table from 1 to 10. Display only the results that are even.
# Explanation: Generate each multiplication result inside a loop. Use an if condition to check whether the result is even.
# n = int(input())
# for i in range(1,11):
#     i = i*n
#     print(i)

# Accept an integer and count how many digits are greater than 5.
# Explanation: Extract the last digit using % 10, check whether it is greater than 5, and remove it using // 10.
# n = int(input())
# count = 0
# while n!=0:
#     digit = n%10
#     if digit>5:
#         count+=1
#     n = n//10
# print(count)

# Accept an integer and calculate the product of all its digits.
# Explanation: Extract every digit and multiply it into a variable initialized to 1. Handle zero separately.
# n = int(input())
# product = 1
# while n!=0:
#     digit = n%10
#     product *= digit
#     n = n//10
# print(product)

# Accept two integers and find their greatest common divisor without using math.gcd().
# Explanation: Use a loop to check common divisors or implement the Euclidean algorithm using repeated remainder operations.
# n1 = int(input())
# n2 = int(input())
# b = min(n1,n2)
# while b>0:
#     if n1%b==0 and n2%b==0:
#         print(b)
#         break
#     b = b-1

#Accept two integers and calculate their least common multiple without using math.lcm().
#  Accept two integers and calculate their least common multiple without using math.lcm().
# Accept two integers and calculate their least common multiple without using math.lcm().
# Explanation: Start checking multiples of the larger number until a number divisible by both inputs is found.

         
0;9 bnnnn


        

