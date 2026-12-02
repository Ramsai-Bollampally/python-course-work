#Type conversion
print("Type conversions")
#Type conversions
print("1.implicit Type conversion")
n1 = 10
n2 = 5.25
n3  = n1+n2
print(n3)

print("2.Explicit Conversion")
n = 10/4
print(int(n))

print(int(2.9999999999)) #until 16 elements it removes the fraction after .

#After decimal
print("Interger to another datatype conversion")
num = 10
print(type(num), num)
float_val = float(num)
str_val = str(num)
bool_val = bool(num)
print(float_val, type(float_val))
print(str_val, type(str_val))
print(bool_val, type(bool_val))

print("Float to int, str, boolean type conversions")
val = 4.56
print(type(val))
int_val = int(val)
print(int_val,type(int_val))
str_val = str(val)
print(str_val, type(str_val))

bool_val = bool(val)
print(bool_val, type(bool_val))

print("String type integer value to int,float,bool,list,tuple, and set type")

s = "4563"
print(s, type(s))
print(int(s))
print(float(s))
print(bool(s))
print(tuple(s), set(s))
print(list(s))

print("String type str value to list ,tuple, and set type conversions")

s = "Codegnan"
print(s, type(s))
print(bool(s))
print(tuple(s), set(s))
print(list(s))





