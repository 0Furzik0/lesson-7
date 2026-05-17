'''class Error(BaseException):
    def __str__(self):
        return "Cant be 0 points"

def calculate():
    m=1
    list=[1,4,7,4,5,6,5 ,0]
    for n in list:
        m*=n
    if m==0:
        raise Error
    else:
        print(m)


try:
    calculate()
except Error as a:
    print(a)
    print("0 points error")
except BaseException as e:
    print("Other error")'''

import warnings
class Value_Error(BaseException):
    def __str__(self):
        return "Cant divide on 0"
a=int(input("Write first number"))
warnings.warn("Cant divide on 0")
print('----------------------------')
b=int(input("Write second number"))
if b == 0:
    raise Value_Error
else:
    pass
print(a/b)