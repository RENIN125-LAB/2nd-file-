a=int(input("enter maths mark"))
b=int(input("enter physics mark"))
c=int(input("enter chemstry mark"))
d=int(input("enter computer science mark"))
e=int(input("enter english mark"))
f=int(input("enter language mark"))
g=int(input("enter total mark "))
h=int(input("enter 100 to multiply"))
Percentage= (a+b+c+d+e+f)/g*h
print(Percentage)

if Percentage >=90:
 print(" Grade A ")
elif Percentage >=80:
 print(" Grade B ")
elif Percentage >=70:
 print(" Grade C ")
elif Percentage >=60:
 print(" Grade D ")
elif Percentage <=50:
 print(" Grade E ")
else:
 print("synatx erorr")