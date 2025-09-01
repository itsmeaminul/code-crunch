import string

def is_pangram(sentence):
    
   set_all_sen_char = set(sentence.lower())
   set_all_ascii_char = set(string.ascii_lowercase)

   return set_all_ascii_char.issubset(set_all_sen_char)
    

# Test
print(is_pangram("The quick brown fox jumps over the lazy dog"))  # Output: True
print(is_pangram("Hello World"))