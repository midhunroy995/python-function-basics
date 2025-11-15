#write a python function that takes a number and returns its square

number = int(input("Enter the number: "))

def square(n):
  
  sq = n * n
  return sq

squared_number = square(number)

print(f"The given number square is {squared_number}")
