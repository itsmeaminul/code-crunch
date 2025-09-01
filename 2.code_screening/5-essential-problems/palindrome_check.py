# def is_palindrome(s):
#     """
#     Check if the given string is a palindrome.
    
#     A palindrome reads the same forwards and backwards, ignoring case and non-alphanumeric characters.
    
#     :param s: The string to check.
#     :return: True if s is a palindrome, False otherwise.
#     """
#     # Normalize the string: remove non-alphanumeric characters and convert to lowercase
#     normalized_str = ''.join(char.lower() for char in s if char.isalnum())
    
#     # Check if the normalized string is equal to its reverse
#     return normalized_str == normalized_str[::-1]

# # Test cases
# if __name__ == "__main__":
#     print(is_palindrome("Racecar"))  # Output: True


# def is_palindrome(s):

#     # normalize the input string
#     normalize_s = ''.join(char.lower() for char in s if char.isalnum())

#     return normalize_s == normalize_s[::-1]

# # Test
# example_string = "mad.am"
# print(is_palindrome(example_string))

def is_palindrome(s):

    normalized_s = ''

    s = s.lower()
    # Check if the normalized string is equal to its reverse
    for char in s:
        if char.isalnum():
            normalized_s += char

    left = 0
    right = len (normalized_s) - 1

    while left < right:
        if normalized_s[left] != normalized_s[right]:
            return False
        left += 1
        right -= 1
    return True
# Test cases
print(is_palindrome("madAm"))  # True    

