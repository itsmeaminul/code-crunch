# def reverse_string(s):
#     """
#     This function takes a string s and returns the string reversed.
    
#     :param s: The string to be reversed
#     :return: The reversed string
#     """
#     return s[::-1]

# # Test cases
# if __name__ == "__main__":
#     print(reverse_string("hello"))  # Output: "olleh"
#     # print(reverse_string("Python"))  # Output: "nohtyP"
#     # print(reverse_string("12345"))   # Output: "54321"
#     # print(reverse_string(""))         # Output: ""

def reverse_string(s):
    return s[::-1]

# Test
string1 = "hello"
print(reverse_string(string1))  # Output: "olleh"