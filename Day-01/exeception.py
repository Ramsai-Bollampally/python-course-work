a=10
b=40
try:
   with open("file.txt","r") as f:
       print(f.read())
       c=a/b
except ZeroDivisionError:
    print("you cannot divide a number by zero")
else:
    print(c)
finally:
    print("code executed")