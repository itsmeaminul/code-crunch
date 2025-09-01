# **Essential Problems:**

### ✅ **1. Reverse a String**

#### 📘 Description:

Reverse the characters in a given string.

**Example:**

```python
Input: "hello"
Output: "olleh"
```

#### 📈 Complexity & Uses:

- **Time:** O(n), **Space:** O(n)
- Used in string manipulation, palindrome checks, and parsing.

#### 🔢 Pseudocode:

```pgsql
function reverse_string(s):
    return s from end to start
```

#### 🐍 Python Code:

```python
def reverse_string(s):
    return s[::-1]

# Test
print(reverse_string("hello"))  # Output: "olleh"
```

#### 📝 Notes:

- Mention Pythonic slicing.
- Could also use 2-pointer method for interviews.

------

### ✅ **2. Check if a String is a Palindrome**

#### 📘 Description:

A palindrome reads the same forward and backward.

**Example:**

```
pythonCopyEditInput: "madam"
Output: True
```

#### 📈 Complexity & Uses:

- **Time:** O(n), **Space:** O(1)
- Used in NLP, DNA sequence analysis, etc.

#### 🔢 Pseudocode:

```javascript
function is_palindrome(s):
    compare s with reversed s
```

#### 🐍 Python Code:

```python
def is_palindrome(s):
    return s == s[::-1]

# Test
print(is_palindrome("madam"))  # Output: True
```

#### 📝 Notes:

- For more complex cases, mention ignoring punctuation and case.
- Interviewers like seeing manual 2-pointer approach too.

------

### ✅ **3. Find Maximum Number in List**

#### 📘 Description:

Return the largest number from a list of integers.

**Example:**

```python
Input: [3, 1, 9, 4]
Output: 9
```

#### 📈 Complexity & Uses:

- **Time:** O(n), **Space:** O(1)
- Used in leaderboards, analytics, comparisons.

#### 🔢 Pseudocode:

```lua
function find_max(arr):
    max = arr[0]
    for each number in arr:
        if number > max:
            max = number
    return max
```

#### 🐍 Python Code:

```python
def find_max(arr):
    max_num = arr[0]
    for num in arr:
        if num > max_num:
            max_num = num
    return max_num

# Test
print(find_max([3, 1, 9, 4]))  # Output: 9
```

#### 📝 Notes:

- Interviewers may ask for **manual implementation** even if `max()` exists.

------

### ✅ **4. FizzBuzz**

#### 📘 Description:

Print numbers from 1 to n. For multiples of 3, print "Fizz", for 5 print "Buzz", for both print "FizzBuzz".

**Example:**

```python
Input: 5
Output: [1, 2, "Fizz", 4, "Buzz"]
```

#### 📈 Complexity & Uses:

- **Time:** O(n), **Space:** O(n)
- Great for testing logic, condition handling.

#### 🔢 Pseudocode:

```bash
function fizz_buzz(n):
    for i in 1 to n:
        if i % 3 == 0 and i % 5 == 0:
            print FizzBuzz
        elif i % 3 == 0:
            print Fizz
        elif i % 5 == 0:
            print Buzz
        else:
            print i
```

#### 🐍 Python Code:

```python
def fizz_buzz(n):
    result = []
    for i in range(1, n+1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(i)
    return result

# Test
print(fizz_buzz(5))  # Output: [1, 2, 'Fizz', 4, 'Buzz']
```

#### 📝 Notes:

- Practice writing this fast—common first-round filter.
- Can mention test-driven development (TDD) for this type.

------

### ✅ **5. Two Sum Problem**

#### 📘 Description:

Find indices of two numbers that add up to a target sum.

**Example:**

```python
Input: nums = [2, 7, 11, 15], target = 9
Output: [0, 1]
```

#### 📈 Complexity & Uses:

- **Time:** O(n), **Space:** O(n)
- Hashing-based search problems, frequently asked at FAANG.

#### 🔢 Pseudocode:

```perl
function two_sum(arr, target):
    create empty map
    for each index, number in arr:
        if (target - number) in map:
            return [map[target - number], index]
        else:
            map[number] = index
```

#### 🐍 Python Code:

```python
def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        diff = target - num
        if diff in seen:
            return [seen[diff], i]
        seen[num] = i

# Test
print(two_sum([2, 7, 11, 15], 9))  # Output: [0, 1]
```

#### 📝 Notes:

- Always mention brute-force O(n²) vs optimal O(n) with hashmap.
- Common Leetcode/Easy-Medium level filter question.