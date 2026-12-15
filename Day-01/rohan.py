# # import numpy as np
# # arr=np.array([1, 2, 3])
# # arr1=np.array([[1, 2, 3], [4, 5, 6]])

# # print(arr)
# # print(arr1)
# # x=np.random.rand(5,6)
# # print(x)

# # y=np.arange(1,10,2)
# # print(y)

# # arr1=np.array([[1,2,3],[4,5,6]])

# # print(arr1.size)
# # print(arr1.shape)
# # print(arr1.dtype)
# # #flattening and reshaping
# # mat=np.array([[1,2],[3,4],[5,6]])
# # print(mat)
# # newmat=mat.reshape(2,3)
# # print(newmat)
# # mat2=mat.flatten()
# # print(mat2)
# # #stacking & splitting
# # print(np.hstack((arr1,)))
# # print(np.vstack((arr1,)))

# # c=np.array([[1,2,3],[4,5,6]])
# # print(np.hsplit(c,3))
# # #print(np.vsplit(c,2))
# # print(np.vsplit(c,2))
# # c=np.array([[1,2,],[4,5,]])
# # print(c)
# # print(np.transpose(c))
# # print(np.linalg.inv(c))
# # print(np.linalg.det(c))
# # print(np.linalg.eig(c))

# # list=[1,2,3,4,5,7]
# # def missing_number(list):
# #     n=len(list)+1
# #     total=n*(n+1)//2
# #     sum_of_list=sum(list)
# #     missing_number=total-sum_of_list
# #     return missing_number
# # print(missing_number(list))
# # l1=[10,24,33,24,15,46,67,50]
# # max=l1[0]
# # smax=l1[0]
# # for i in range(len(l1)):
# #     if max<l1[i]:
# #         smax=max
# #         max=l1[i]
# #         print(max,smax)
# #         min=l1[0]
# #         smin=l1[0]
# #         smin1=l1[0]
# #         for j in range(len(l1)):
# #             if min>l1[j]:
# #                 smin1=smin
# #                 smin=min
# #                 min=l1[j]

# #two sum
# # nums=[2,7,11,15]
# # target=9
# # def two_sum(nums, target):
# #     for i in range(len(nums)):
# #         for j in range(i + 1, len(nums)):
# #             if nums[i] + nums[j] == target:
# #                 print(i, j)

# # two_sum(nums, target)
# # l=[6,7,8,1,2,3,4,5]
# # k=2
# # l1=l[-k:][k+1::-1]
# # l2=l[:-k]
# # print(l1+l2)
# char=""
# if "worse" in char:
#     char=char.replace("worse","better")  
#     print(char)
# else:
#     print("i feel not good")   
# arr=[20.30.40,50,60,70]
# # 0,1,2,3,4,5,
# target=90
# def inperpo(arr,target):
#     low=0
#     high=len(arr)-1
#     while low=high and target>=arr[low] and target<=arr[high]:
#          if low=high 
# arr=[2,4,6,8,10,12,14,16]
# target=16
# def binary(arr,target,low,high):
#     while low<=high:
#         mid = (low+high)//2
#         if arr[mid]==target:
#             return mid
#         elif arr[mid] < target:
#             low = mid+1
#         else:
#             high=mid-1
#     return -1

# def expo(arr,target):
#     if arr[0]==target:
#         return 0
    
#     i=1
#     while i<len(arr) and arr[i]<=target:
#         i*=2
   
#     return binary(arr,target,i//2,min(i,len(arr)-1))
# print(expo(arr,target)) 
# sorting
# bubble sort
# a=[2,3,1,5,19,4,6]
# n=len(a)
# for i in range(n):
#     for j in range(0, n-i-1):
#         if a[j] > a[j+1]:
#             a[j], a[j+1] = a[j+1], a[j]
#             print(a)
# print("sorted array is:",a) 
# a = 10
# b = 20
# b = a + b
# a = b - a
# b = b - a
# print(a, b)
#selection sort
# a=[64, 25, 13, 15, 70,1]
# print("original array:",a)
# n=len(a)
# for i in range(n):
#     min_idx=i
#     for j in range(i+1,n):
#         if a[j]<a[min_idx]:
#             min_idx=j
#     a[i],a[min_idx]=a[min_idx],a[i]
# print(a)
#insertion sort
# a=[12,13,15,11,2,5,8]
# n=len(a)
# for i in range(1,n):
#     key=a[i]
#     for j in range(i-1, n-1):
#         a[i]=a[j]
#         if a[j]>key:
#             a[j+1]=a[j]
#         else:
#             break
#     a[j+1]=key
# print(a)
#merge sort
# import array

# from numpy import stack


# array = [38, 27, 43, 3, 9, 82, 10]
# def merge_sort(arr):
#     if len(arr) > 1:
#         mid = len(arr) // 2
#         L = arr[:mid]
#         R = arr[mid:]

#         merge_sort(L)
#         merge_sort(R)

#         i = j = k = 0

#         while i < len(L) and j < len(R):
#             if L[i] < R[j]:
#                 arr[k] = L[i]
#                 i += 1
#             else:
#                 arr[k] = R[j]
#                 j += 1
#             k += 1

#         while i < len(L):
#             arr[k] = L[i]
#             i += 1
#             k += 1

#         while j < len(R):
#             arr[k] = R[j]
#             j += 1
#             k += 1
#     return arr
# print(merge_sort(array))
# quick sort
# array=[10, 7, 8, 9, 1, 5]
# def partition(arr, low, high):
#     i = (low - 1)
#     pivot = arr[high]

#     for j in range(low, high):
#         if arr[j] < pivot:
#             i = i + 1
#             arr[i], arr[j] = arr[j], arr[i]

#     arr[i + 1], arr[high] = arr[high], arr[i + 1]
#     return (i + 1)
# print(partition(array,0,len(array)-1))
#   
# from collections import deque
# a=[5,3,8,6,2,7,4,1]
# def bfs(graph, start):
#     visited = set()
#     queue = deque([start])
#     visited.add(start)
#     while queue:
#         node = queue.popleft()
#         print("Visiting:", node)
#         for neighbor in graph.get(node, []):
#             if neighbor not in visited:
#                 visited.add(neighbor)
#                 queue.append(neighbor)
# print("BFS complete")

# class stack:
#     a=[10.20,30,40,50]
#     def __init__(self):
#         self.items = []
#     def is_empty(self):
#         return len(self.items) == 0
#     def push(self, item):
#         self.items.append(item)
#     def pop(self):
#         if not self.is_empty():
#             return self.items.pop()
#         else:
#             return "stack is empty"
#     def peek(self):
#         if not self.is_empty():
#             return self.items[-1]
#         else:
#             return "stack is empty"
#     def size(self):
#         return len(self.items)
#     print("stack created")



