#write a function that returns true if a word starts and ends with the same letter.

word = input("Enter your word: ")

def same_word(w):

  if len(w) > 0 and w[0].lower() == w[-1].lower():  # case-insensitive
        return True
  else:
      return False
  

sw = same_word(word)