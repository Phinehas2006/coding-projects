numbers = [ 5, 2, 5, 2, 2]
for num in numbers:
  x = num * 'x'
  print(x)

"""
Phone = input("Enter your Phone Number: ")
if Phone == "1234":
 print("One,Two, Three,Four")
 """

Phone = input("Enter your Phone Number: ")
digit_mapping = {
  "1": "one",
  "2": "Two",
  "3": "Three",
  "4": "Four",
}
output= " "
for ch in Phone:
  output += digit_mapping.get(ch, "!") + " "
print(output)

  