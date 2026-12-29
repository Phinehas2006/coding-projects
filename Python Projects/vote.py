is_citizen = input("Are you a citizen? (yes/no): ").strip().lower() == "yes"
if is_citizen == True:
    age = int(input("What is your age? "))
    if age >= 18:
        print("You are eligible to vote.")
    else:
     print("YOU are not eligible to vote.")
else:
  print("YOU must be a citizen to vote.")
