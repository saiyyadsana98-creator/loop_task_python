print( "print 1-100")
for i in range (1,101):
    print(i)

print("countdown timer")
count=10
while count > 0 :
    print ("count :",count)
    count =count-1

print(" break and countinue")
for i in range (1,20):
    if i==7:
        break
    if i==6:
        continue
    print (i)

print("iterate over string")

string = " hello python "
for char in string:
    print(char)

print(" multiplication table")

n= int(input ('enter a number :'))
for i in range (1,11):
    print (n,"*",i,"=",n*i)

print("range with step ")

for i in range (1,30,3):
    print (i)

print(" loop and condition ")
n=int(input("enter a number:"))
if n%2 ==0:
    print (n,"number is even")
else:
    print(n,"number is odd")

print(" loop and condition")

student_marks= [75,23,64,35,41]
total=0
for mark in student_marks:
    total=total+mark
average = total / len(student_marks)
print ("total marks is ",total )
print("average marks is",average)
