"""
 x= int(input("Enter the value of x : "))
y= int(input("Enter the value of y : "))

if x < y:
    print(f"{x} is less than {y}")
else:
    print(f"{y} is less than {x}")


score = int(input("Enter your Score : "))
if score >=90 and score < 100:
    print(" your grade is A")
elif score >=80 and score < 90:
     print(" your grade is B")
elif score >=70 and score < 80:
    print(" your grade is C")
elif score >=60 and score < 70:
    print(" your grade is D")
else: 
    print(" Score cannot be bigger than 100, or less than 0")
    

x = int(input("Enter the value of x : "))
while x < 10:
    print(x)
  
i= 0
while i!=3:
    print("Meow")
    i = i+1
      """
while True:
    try:
       x= int(input("Enter the value of x : "))
    except ValueError:
       print("Please enter a valid integer value for x.")
    else:
       break


print(f"the value of x is {x}")



 
