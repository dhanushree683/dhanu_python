#check whether the number is positive or negative or 0
num = int(input("Enter a number: "))

if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")

    
#operator 
a=int(input("enter the number:"))
b=int(input("enter the second number:"))
print("addition=",a+b)
print("subtraction=",a-b)
print("multiplication",a*b)
print("division=",a/b) 

#odd or even
#given nuber is odd or even
num=int(input("enter the number:"))
if num%2==0:
    print("number is even")
else: 
    print("number is odd")    


#conditon statement and loop
num = int(input("Enter a number: "))

if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")

print("Numbers from 1 to 5:")
for i in range(1, 6):
    print(i)

#prime number
num = int(input("Enter a number: "))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print(num, "is not a prime number")
            break
    else:
        print(num, "is a prime number")
else:
    print("Not a prime number")


#prime number in range 
num = int(input("Enter a number: "))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print(num, "is not a prime number")
            break
    else:
        print(num, "is a prime number")
else:
    print("Not a prime number")


#reverse number
num = int(input("Enter a number: "))
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

print("Reverse =", rev) 


#palindrome
num = int(input("Enter a number: "))
temp = num
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

if temp == rev:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")

#armstrong number
num = int(input("Enter a number: "))
temp = num
sum = 0

while temp > 0:
    digit = temp % 10
    sum = sum + digit ** 3
    temp = temp // 10

if sum == num:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")


#fibonacci number
n = int(input("Enter number of terms: "))

a = 0
b = 1

print("Fibonacci Series:")

for i in range(n):
    print(a)
    c = a + b
    a = b
    b = c

#factorial of number
num = int(input("Enter a number: "))
fact = 1

for i in range(1, num + 1):
    fact = fact * i

print("Factorial =", fact)

#sum of digits
num=int(input("enter the number:"))
sum = 0
while num>0:
    digit = num%10
    sum+=digit
    num =num//10
print("sum of digits=",sum)

#product of digits 
num = int(input("enter the number:"))
product = 1
while num>0:
    digit = num%10
    product*=digit
    num = num//10
print("product of digit is :",product)


#armstrong number in range
start = int(input("Enter start range: "))
end = int(input("Enter end range: "))

print("Armstrong numbers are:")

for num in range(start, end + 1):
    temp = num
    sum = 0
    digits = len(str(num))

    while temp > 0:
        digit = temp % 10
        sum += digit ** digits
        temp = temp // 10

    if sum == num:
        print(num)

#nth fibonacci number
n = int(input("Enter value of n: "))

a = 0
b = 1

if n == 1:
    print(a)
elif n == 2:
    print(b)
else:
    for i in range(3, n + 1):
        c = a + b
        a = b
        b = c

    print("nth fibonacci number =", b)        