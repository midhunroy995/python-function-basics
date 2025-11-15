# Write a function that takes a list of numbers and returns the maximum.
def find_max(numbers):
 
  max_num = numbers[0]

  for num in numbers:
    if num > max_num:
      max_num = num

  return max_num

print(find_max([10,20,50,100,40,25]))