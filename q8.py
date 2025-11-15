#  Write a function that takes a list and returns it reversed

my_list = [10,20,40,80,90,45]

def list_reversed (l):
  list_reversed = []

  for item in l:
    list_reversed.insert(0, item)
  
  return list_reversed

print(list_reversed(my_list))
