numbers= [ 1, 20, 4, 5, 6, 67, 456]
max = numbers[0]
min = numbers[0]
for num in numbers:
   if num > max :
      max = num
   if num < min :
      min = num
print(f"The biggest number is {max}, and the smallest number is {min}")
numbers.append(323)
numbers.remove(4)
"""
remove last item in list using pop
remove everything in list using clear
count number of particular item using count

"""
numbers.pop()  
print( 84 in numbers)
print(numbers.count(5))
numbers.sort()
numbers.reverse()
print(numbers)