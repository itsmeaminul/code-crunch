from collections import Counter
def is_anagram(s1, s2):
    return sorted(s1.lower())==sorted(s2.lower())
    # return Counter(s1)==Counter(s2)



# Test
s1 = "listen"
s2 = "SILENT"
# print(sorted(s1))
print(is_anagram(s1,s2))