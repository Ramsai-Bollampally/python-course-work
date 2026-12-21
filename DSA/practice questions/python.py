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
n = int(input())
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




