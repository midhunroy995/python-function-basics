#Write a function that takes a list and returns a new list with even numbers only.

numbers = [20, 40, 50, 60, 80, 90]

def even_list(n):
    new_list = []
    for i in n:
        if i % 2 == 0:   # check even
            new_list.append(i)
    return new_list

el = even_list(numbers)
print(el)

    