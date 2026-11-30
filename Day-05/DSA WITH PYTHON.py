#reverse specific part of an array
# def reverse_specific_part(arr):
#     i = int(input("enter i"))
#     j = int(input("enter j"))
#     while i<j:
#         temp = arr[i]
#         arr[i] = arr[j]
#         arr[j] = temp
#         i+=1
#         j-=1
#     return arr
# arr = list(map(int, input().split()))
# print(reverse_specific_part(arr))

##rotate the array k number of times
# arr = list(map(int, input().split()))
# i = 0
# j = 1
# last = arr[n-1]
# n = len(arr)
# k = int(input("enter k"))
# k = k%n
# while i<k and j<n-1:
#     arr[j] = arr[j-1]
#     arr[0] = last
#     i+=1
#     j+=1
# arr = list(map(int, input().split()))
# print(arr)

##rotate k number of times
# arr = list(map(int, input().split()))
# k = int(input("enter k"))
# n = len(arr)
# if n>0:
#     k = k%n
#     for i in range(k):
#         last = arr[n-1]
#         for j in range(-1, 0, -1):
#             arr[j] = arr[j-1]
#         arr[0] = last
# print(arr)

# def rotate(arr):
#     k = int(input())
#     n = len(arr)
#     if n==0:
#         return arr
#     k = k%n
#     for i in range(k):
#         last = arr[n-1]
#         for j in range(n-1, 0 , -1):
#             arr[j] = arr[j-1]
#         arr[0] = last
#     return arr
# arr = list(map(int,input().split()))
# print(rotate(arr))

#rotate an arr optimal soln:
# def reverse(arr,l,r):
#     i = l
#     j = r
#     while i<j:
#         temp = arr[i]
#         arr[i] = arr[j]
#         arr[j] = temp
#         i+=1
#         j-=1
# def rotate(arr):
#     k = int(input("enter k"))
#     n = len(arr)
#     if n==0:
#         return arr
#     k = k%n
#     reverse(arr, n-k, n-1)
#     reverse(arr, 0, n-k-1)
#     reverse(arr, 0, n-1)
#     return arr
# arr = list(map(int, input().split()))
# print(rotate(arr))

# ARRAY LEADERS OPTMAL SOL:
# def leaders(arr):
#     n = len(arr)
#     ans = []
#     if n == 0:
#         return ans
#     maxi = arr[n-1]
#     ans.append(maxi)
#     for i in range(n-2,-1,-1):
#         if arr[i]>maxi:
#             maxi = arr[i]
#             ans.append(maxi)
#     ans.reverse()
#     return ans
# arr = list(map(int, input().split()))
# print(leaders(arr))

#segregate 0's and 1's using inplace:
# def segregate(arr):
#     count = 0
#     n = len(arr)
#     for i in range(n):
#         if arr[i] == 0:
#             count+=1
#     for i in range(count):
#         arr[i] = 0
#     for i in range(count, n):
#         arr[i] = 1
#     return arr
# arr = list(map(int, input().split()))
# print(segregate(arr))     

#more optimal soln for segregate 0 and 1's
# def segregate(arr):
#     n = len(arr)
#     i = 0
#     j = n-1
#     while i<j:
#         while(i<n and arr[i]!=1):
#             i+=1
#         while(j>=0 and arr[j]!=0):
#             j-=1
#         if i>j:
#             break
#         arr[i],arr[j] = arr[j],arr[i]
#     return arr
# arr = list(map(int, input().split()))
# print(segregate(arr))

#optimal soln for -ve at end & +ve at starting
# def segregate(arr):
#     temp = []
#     n = len(arr)
#     for i in range(n):
#         if arr[i]>=0:
#             temp.append(arr[i])
#     for i in range(n):
#         if arr[i]<0:
#             temp.append(arr[i])
#     for i in range(n):
#         arr[i] = temp[i]
#     return arr
# arr = list(map(int, input().split()))
# print(segregate(arr))

#optimal soln for sorting 0's and 1's 2's without any buit-in fcntion
# def sort(arr):
#     zero = 0
#     one = 0
#     two = 0
#     n = len(arr)
#     for i in range(n):
#         if arr[i] == 0:
#             zero+=1
#         elif arr[i] == 1:
#             one+=1
#         else:
#             two+=1
#     idx = 0
#     for i in range(zero):
#         arr[idx] = 0
#         idx+=1
#     for i in range(one):
#         arr[idx] = 1
#         idx+=1
#     for i in range(two):
#         arr[idx] = 2
#         idx+=1
#     return arr
# arr = list(map(int,input().split()))
# print(sort(arr))

#DNF for sorting 0's 1's and 2's
# def dutch(arr):
#     l = 0
#     m = 0
#     n = len(arr)
#     h = n-1
#     while m<=h:
#         if arr[m] == 0:
#             arr[m],arr[l] = arr[l],arr[m]
#             l+=1
#             m+=1
#         elif arr[m] == 1:
#             m+=1
#         else:
#             arr[m],arr[h] = arr[h],arr[m]
#             h-=1
#     return arr
# arr = list(map(int,input().split()))
# print(dutch(arr))

#prefix optimal soln:
# def prefix(arr):
#     n = len(arr)
#     p = [0]*n
#     if n ==0:
#        return p
#     p[0] = arr[0]
#     for i in range(1,n):
#         p[i] = p[i-1]+arr[i]
#     return p
# arr = list(map(int, input().split())) 
# print(prefix(arr))  

#equilibrium point problem
# def Equilibrium(arr):
#     n = len(arr)
#     for i in range(n):
#         rsum = 0
#         lsum = 0
#         for j in range(i-1,-1,-1):
#             lsum += arr[j]
#         for j in range(i+1,n):
#             rsum += arr[j]
#         if lsum == rsum:
#             return i
#     return -1'
# arr = list(map(int, input().split()))
# print(Equilibrium(arr))
