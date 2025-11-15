#  Write a function that counts vowels in a string.

word = str(input("Enter your word: "))

def vowel_count(v):
  vowels = "aeiouAEIOU"

  count = 0

  for char in v :
    if char in vowels:
       count += 1

  return count

  

print(vowel_count(word))