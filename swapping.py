a=input("enter a value first")
b=input("enter a value second")
#display original value
print(f"Original values:a={a},b={b}")
#swap the values using temporary variable
temp =a
a=b
b=temp
#swapped values display
print(f"swapped values:a={a},{b}")


#calendar

import calendar
year=int(input("enter year"))
month=int(input("enter month"))
cal =calendar.month(year,month)
print(cal)
