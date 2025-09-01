# **Code Screening Preparation for Interview**

# 📘 Problem Index

## 🔤 String Problems
1. [Reverse a String](#1-reverse-a-string)
2. [Check if a String is a Palindrome](#2-check-if-a-string-is-a-palindrome)
3. [Recursive Reverse String](#22-recursive-reverse-string)
4. [Pangram Check](#23-pangram-check)
5. [Anagram Check](#25-anagram-check)
6. [String Matching (Naive)](#21-string-matching-naive)

## 🔢 List & Array Problems
7. [Find Maximum Number in List](#3-find-maximum-number-in-list)
8. [FizzBuzz](#4-fizzbuzz)
9. [Two Sum Problem](#5-two-sum-problem)

## 🔁 Sorting Algorithms
10. [Merge Sort](#6-merge-sort)
11. [Bubble Sort](#7-bubble-sort)
12. [QuickSort](#8-quicksort)
13. [Selection Sort](#9-selection-sort)
14. [Insertion Sort](#10-insertion-sort)
15. [Heap Sort](#11-heap-sort)

## 🔍 Search Algorithms
16. [Linear Search](#15-linear-search)
17. [Binary Search](#16-binary-search)
18. [Brute-Force: Search (General Case)](#27-brute-force-search-general-case)
19. [Brute-Force: Find All Pairs with Given Sum](#28-brute-force:-find-all-pairs-with-given-sum)

## 🔄 Recursion & DP
20. [Recursion: Factorial](#12-recursion-factorial)
21. [Dynamic Programming – Fibonacci (Memorization)](#13-dynamic-programming:-fibonacci-memorization)

## 🔗 Linked List & Graph
22. [Linked List – Detect Cycle (Floyd's Algorithm)](#14-linked-list:-detect-cycle-floyds-algorithm)
23. [Breadth-First Search (BFS)](#17-breadth-first-search-bfs)
24. [Depth-First Search (DFS)](#18-depth-first-search-dfs)
25. [Graph – BFS Traversal](#19-graph-bfs-traversal)
26. [Dijkstra’s Algorithm](#20-dijkstras-algorithm)

## 📉 Math & Optimization
27. [Loss Function: Mean Squared Error (MSE)](#24-loss-function:-mean-squared-error-mse)
28. [Greedy Algorithm: Activity Selection Problem](#26-greedy-algorithm:-activity-selection-problem)

## **1. Reverse a String**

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

## **2. Check if a String is a Palindrome**

#### 📘 Description:

A palindrome reads the same forward and backward.

**Example:**

```python
Input: "madam"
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

## **3. Find Maximum Number in List**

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

## **4. FizzBuzz**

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

## **5. Two Sum Problem**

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

```bash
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

----

- **Sorting**
- **Recursion**
- **Dynamic Programming (DP)**
-  **Linked List**
-  **Graph**

------

# ▁▃▄▆█ **Sorting Algorithm**

6. Merge Sort
7. Bubble Sort
8. QuickSort
9. Selection Sort
10. Insertion Sort
11. Heap Sort

## Sorting Algorithms Comparison Table

| **Feature**          | **Merge Sort**         | **Bubble Sort**           | **QuickSort**              | **Heap Sort**         | **Insertion Sort**        | **Selection Sort**       |
| -------------------- | ---------------------- | ------------------------- | -------------------------- | --------------------- | ------------------------- | ------------------------ |
| **Type**             | Divide & Conquer       | Brute-force               | Divide & Conquer           | Comparison-based      | Incremental (Build-up)    | Selection-based          |
| **Best Time**        | `O(n log n)`           | `O(n)` (best-case sorted) | `O(n log n)`               | `O(n log n)`          | `O(n)` (best-case sorted) | `O(n²)`                  |
| **Average Time**     | `O(n log n)`           | `O(n²)`                   | `O(n log n)`               | `O(n log n)`          | `O(n²)`                   | `O(n²)`                  |
| **Worst Time**       | `O(n log n)`           | `O(n²)`                   | `O(n²)` (unbalanced pivot) | `O(n log n)`          | `O(n²)`                   | `O(n²)`                  |
| **Space Complexity** | `O(n)`                 | `O(1)`                    | `O(log n)`                 | `O(1)`                | `O(1)`                    | `O(1)`                   |
| **Stable?**          | Yes                  | Yes                     | ❌ No (unless modified)     | ❌ No                  | Yes                     | ❌ No                     |
| **In-place?**        | ❌ No                   | Yes                     | Yes                      | Yes                 | Yes                     | Yes                    |
| **Parallelizable?**  | Yes                  | ❌ No                      | ⚠️ With effort              | ⚠️ Possible            | ❌ Not ideal               | ❌ Not ideal              |
| **Use Case**         | Guaranteed performance | Teaching only             | General fast sort          | Large datasets, heaps | Small or nearly sorted    | Simplicity, fixed memory |

## 🧠 Summary Guide:

| **Algorithm**      | **Best For**                                           | **Avoid When**                          |
| ------------------ | ------------------------------------------------------ | --------------------------------------- |
| **Merge Sort**     | Stable sort, guaranteed `O(n log n)`, external sorting | Memory is tight                         |
| **QuickSort**      | General-purpose fast sorting                           | Data is already sorted (worst-case hit) |
| **Heap Sort**      | Sorting where memory is constrained                    | Stability is needed                     |
| **Insertion Sort** | Very small or nearly sorted datasets                   | Large or random datasets                |
| **Bubble Sort**    | Teaching basics of sorting                             | Real-world use                          |
| **Selection Sort** | Simplicity, no extra memory                            | Performance-critical apps               |

### ✨ Real-World Notes:

- **Merge Sort**: Common in merge-heavy situations (e.g., Linked Lists, external file sorting).
- **QuickSort**: Standard sort in Python (`Timsort` combines QuickSort & Merge).
- **Heap Sort**: Under the hood of many **priority queues**.
- **Insertion Sort**: Ideal for live input (e.g., card games, low-latency apps).
- **Bubble & Selection Sort**: Good for understanding sorting mechanics in education.

---

## **6. Merge Sort**

#### 📘 Description:

A divide-and-conquer sorting algorithm that splits the array, sorts each half, and merges them.

**Example:**

```python
Input: [5, 3, 8, 4]
Output: [3, 4, 5, 8]
```

#### 📈 Complexity & Uses:

- **Time:** O(n log n), **Space:** O(n)
- Used in external sorting, stable sort requirement.

#### 🔢 Pseudocode:

```sql
function merge_sort(arr):
    if length <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)
```

#### 🐍 Python Code:

```python
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left, right):
    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged += left[i:]
    merged += right[j:]
    return merged

# Test
print(merge_sort([5, 3, 8, 4]))  # Output: [3, 4, 5, 8]
```

#### 📝 Notes:

- Clarify **stable** and **divide-and-conquer** properties.
- Be ready to write recursive and iterative versions.

------

## **7. Bubble Sort**

### 📘 Simple Explanation + Example:

Compare adjacent pairs and **swap** if out of order. Repeat until sorted.

**Example:**

```python
Input: [5, 1, 4]
Output: [1, 4, 5]
```

------

### 📈 Complexity & Real-World Usage:

- **Time:** O(n²), **Best Case:** O(n) (if already sorted)
- **Space:** O(1)
- **Used in:** Teaching purposes, not practical for large datasets.

------

### 🔢 Pseudocode:

```bash
function bubble_sort(arr):
    for i from 0 to len(arr):
        for j from 0 to len(arr) - i - 1:
            if arr[j] > arr[j+1]:
                swap arr[j], arr[j+1]
```

------

### 🐍 Python Code:

```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

# Test
print(bubble_sort([5, 1, 4]))  # Output: [1, 4, 5]
```

------

### 📝 Interview Notes:

- Highlight that it's **stable**, **adaptive**, but inefficient.
- Good to demonstrate dry-run.

------

## 8. QuickSort

#### 📘 Simple Explanation + Example:

A divide-and-conquer sorting algorithm. Picks a **pivot** and partitions the array into two sub-arrays:

- Elements less than pivot
- Elements greater than pivot
   Recursively sort both parts.

**Example:**
 Input: `[5, 3, 8, 4]`
 Output: `[3, 4, 5, 8]`

#### 📈 Complexity & Usage:

- Avg Time: O(n log n), Worst: O(n²)
- Space: O(log n)
- **Used in:** databases, standard libraries, compiler sort ops

#### 🧠 Pseudocode:

```bash
function quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    left = [x for x in arr[:-1] if x <= pivot]
    right = [x for x in arr[:-1] if x > pivot]
    return quicksort(left) + [pivot] + quicksort(right)
```

#### 🐍 Python Code:

```python
def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[-1]
    left = [x for x in arr[:-1] if x <= pivot]
    right = [x for x in arr[:-1] if x > pivot]
    return quicksort(left) + [pivot] + quicksort(right)
```

#### 💬 Interview Notes:

- Mention **in-place version** exists (Lomuto/Hoare partitioning).
- Performs well in practice, but unstable in worst-case.
------

## 9. **Selection Sort**

#### 📌 Simple Explanation + Example:

Find the minimum element and move it to the front, repeating for the unsorted part.

**Example:**
 Input: `[3, 1, 5, 2]`
 → Output: `[1, 2, 3, 5]`

------

#### ⏱️ Complexity & Real-World Usage:

- **Time Complexity**: O(n²)
- **Space Complexity**: O(1)
- **Used When**: Simple, predictable behavior needed.

------

#### 🔁 Pseudocode:

```
vbnetCopyEditfor i from 0 to n-1:
  min_idx = i
  for j from i+1 to n:
    if arr[j] < arr[min_idx]:
      min_idx = j
  swap arr[i] and arr[min_idx]
```

------

#### 🐍 Python Code:

```
pythonCopyEditdef selection_sort(arr):
    for i in range(len(arr)):
        min_idx = i
        for j in range(i+1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr
```

------

#### 📝 Interview Notes:

- Very few swaps (good when writes are costly).
- Still slow on large datasets.

----

## 10. **Insertion Sort**

#### 📌 Simple Explanation + Example:

Build the sorted array one element at a time by inserting it into the correct place.

**Example:**
 Input: `[4, 3, 2]`
 → Output: `[2, 3, 4]`

------

#### ⏱️ Complexity & Real-World Usage:

- **Time Complexity**:
  - Best: O(n)
  - Worst: O(n²)
- **Space Complexity**: O(1)
- **Used When**: Nearly sorted or small datasets.

------

#### 🔁 Pseudocode:

```
vbnetCopyEditfor i from 1 to n-1:
  key = arr[i]
  j = i - 1
  while j >= 0 and arr[j] > key:
    arr[j+1] = arr[j]
    j -= 1
  arr[j+1] = key
```

------

#### 🐍 Python Code:

```
pythonCopyEditdef insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr
```

------

#### 📝 Interview Notes:

- Stable sort.
- Efficient for small or nearly sorted arrays.

---

## 11. **Heap Sort**

#### 📌 Simple Explanation + Example:

Turn the array into a heap, repeatedly extract the max and rebuild the heap.

**Heap Sort** is a comparison-based sorting technique based on a **Binary Heap** data structure. It builds a **Max Heap** (or Min Heap), where the largest (or smallest) element is at the root, then repeatedly extracts it and rebuilds the heap.

**Example**:

```
textCopyEditInput: [4, 10, 3, 5, 1]
Step 1: Build Max Heap → [10, 5, 3, 4, 1]
Step 2: Swap max with last, reduce heap → [1, 5, 3, 4, 10]
Step 3: Heapify and repeat → [5, 4, 3, 1, 10]
Final Sorted: [1, 3, 4, 5, 10]
```

------

#### ⏱️ Complexity & Real-World Usage:

- **Time Complexity**: O(n log n)
- **Space Complexity**: O(1)
- **Used When**: Constant memory and guaranteed O(n log n) needed.

------

#### 🔁 Pseudocode:

```
sqlCopyEditBuild max heap from array
Repeat:
  Swap root with last
  Reduce heap size
  Heapify root
```

------

#### 🐍 Python Code:

```
pythonCopyEditdef heapify(arr, n, i):
    largest = i
    l, r = 2*i + 1, 2*i + 2
    if l < n and arr[l] > arr[largest]:
        largest = l
    if r < n and arr[r] > arr[largest]:
        largest = r
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

def heap_sort(arr):
    n = len(arr)
    for i in range(n//2 -1, -1, -1):
        heapify(arr, n, i)
    for i in range(n-1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)
    return arr
```

------

#### 📝 Interview Notes:

- Not stable.
- Good when worst-case time matters.

---

## **12. Recursion: Factorial**

#### 📘 Description:

Compute factorial of a number using recursion.

**Example:**

```python
Input: 5
Output: 120
(5 * 4 * 3 * 2 * 1)
```

#### 📈 Complexity & Uses:

- **Time:** O(n), **Space:** O(n) (due to call stack)
- Used in combinatorics, DP, backtracking.

#### 🔢 Pseudocode:

```bash
function factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)
```

#### 🐍 Python Code:

```python
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)

# Test
print(factorial(5))  # Output: 120
```

#### 📝 Notes:

- Mention stack overflow risk.
- Also practice **tail recursion** and iterative version.

------

## **13. Dynamic Programming: Fibonacci (Memorization)**

#### 📘 Description:

Compute n-th Fibonacci number efficiently using memorization.

**Example:**

```python
Input: 6
Output: 8
(0, 1, 1, 2, 3, 5, 8)
```

#### 📈 Complexity & Uses:

- **Time:** O(n), **Space:** O(n)
- Used in finance, optimization problems, and more.

#### 🔢 Pseudocode:

```bash
function fib(n, memo):
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fib(n-1, memo) + fib(n-2, memo)
    return memo[n]
```

#### 🐍 Python Code:

```python
def fib(n, memo={}):
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fib(n-1, memo) + fib(n-2, memo)
    return memo[n]

# Test
print(fib(6))  # Output: 8
```

#### 📝 Notes:

- Mention **top-down memoization** vs **bottom-up tabulation**.
- Often leads to intro of DP concepts.

------

## **14. Linked List: Detect Cycle (Floyd's Algorithm)**

#### 📘 Description:

Detect if a singly linked list has a cycle.

**Example:**

```python
Input: head → 1 → 2 → 3 → 4 → 2 (cycle)
Output: True
```

#### 📈 Complexity & Uses:

- **Time:** O(n), **Space:** O(1)
- Used in OS scheduling, memory management, and graphs.

#### 🔢 Pseudocode:

```bash
function has_cycle(head):
    slow = head
    fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False
```

#### 🐍 Python Code:

```python
class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False
```

#### 📝 Notes:

- Be ready to **explain Floyd’s Tortoise & Hare**.
- Good to show space-efficient design.

------

# 🔍 **Searching Algorithm**

15. Linear Search
16. Binary Search
17. Breadth-First Search (BFS)
18. Depth-First Search (DFS)
19. Graph – BFS Traversal

### **Comparison Table: Search & Graph Traversal Algorithms**

| **#** | **Algorithm**              | **Type**         | **Data Structure**                 | **Time Complexity** | **Best Use Case**                                   | **Works On**                 |
| ----- | -------------------------- | ---------------- | ---------------------------------- | ------------------- | --------------------------------------------------- | ---------------------------- |
| 1     | Linear Search              | Brute-force      | List/Array                         | O(n)                | Unsorted small datasets                             | Arrays, Lists                |
| 2     | Binary Search              | Divide & Conquer | Sorted Array/List                  | O(log n)            | Fast lookup in sorted arrays                        | Sorted Arrays/Lists only     |
| 3     | Breadth-First Search (BFS) | Graph Traversal  | Queue + Visited Set                | O(V + E)            | Finding shortest path in unweighted graphs          | Graphs (Undirected/Directed) |
| 4     | Depth-First Search (DFS)   | Graph Traversal  | Stack (or Recursion) + Visited Set | O(V + E)            | Exploring deep paths, topological sorting           | Graphs (Undirected/Directed) |
| 5     | BFS Traversal (Graph)      | Graph Traversal  | Queue                              | O(V + E)            | Level-order traversal, finding connected components | Graphs                       |

### 🧭 **Summary Guide: When to Use What**

| **Scenario**                                    | **Recommended Algorithm** |
| ----------------------------------------------- | ------------------------- |
| Search in **unsorted** data                     | Linear Search             |
| Search in **sorted** array                      | Binary Search             |
| Find shortest path in **unweighted graph**      | BFS                       |
| Explore all **paths in a graph**, detect cycles | DFS                       |
| Traverse graph **level-by-level**               | BFS                       |
| Check if a graph is **connected**               | BFS or DFS                |



------

### ✨ **Real-World Notes:**

- 🔍 **Linear Search** is simple and flexible but inefficient for large datasets.
- ⚡ **Binary Search** is extremely fast but only works on sorted collections.
- 🌐 **BFS** is ideal for shortest path problems in **unweighted** graphs (e.g., in routing, puzzle solving).
- 🧭 **DFS** is used in problems like **topological sort**, **cycle detection**, and **maze exploration**.
- 🌳 **Graph BFS Traversal** is frequently used in **social network analysis** and **web crawling**.

---

## 15. Linear Search

#### 📘 Simple Explanation + Example:

Search for a target value in a list by checking each element one-by-one.

**Example:**
 Input: `arr = [5, 3, 7, 1], target = 7`
 Output: `2` (index of 7)

#### 📈 Complexity & Usage:

- Time: O(n)
- Space: O(1)
- **Used when** data is unsorted or small; e.g., searching names in a list.

#### 🧠 Pseudocode:

```bash
for i in 0 to length(arr):
    if arr[i] == target:
        return i
return -1
```

#### 🐍 Python Code:

```python
def linear_search(arr, target):
    for i, val in enumerate(arr):
        if val == target:
            return i
    return -1
```

#### 💬 Interview Notes:

- Simple but inefficient for large datasets.
- Mention: works well for **unsorted data**.

---

## **16. Binary Search**

### 📘 Simple Explanation + Example:

Search in a **sorted array** by repeatedly dividing search space in half.

**Example:**

```python
Input: arr = [1, 3, 5, 7], target = 5
Output: 2
```

------

### 📈 Complexity & Real-World Usage:

- **Time:** O(log n)
- **Space:** O(1) iterative, O(log n) recursive
- **Used in:** Databases, system libraries, search optimization

------

### 🔢 Pseudocode:

```bash
function binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
```

------

### 🐍 Python Code:

```python
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

# Test
print(binary_search([1, 3, 5, 7], 5))  # Output: 2
```

------

### 📝 Interview Notes:

- Must emphasize: **requires sorted input**.
- Mention overflow-safe midpoint: `low + (high - low) // 2`

-----

## **17. Breadth First Search (BFS)**

### 📘 Simple Explanation + Example:

Traverse the graph level-by-level starting from a node using a queue.

**Example:**

```python
Graph = {
    'A': ['B', 'D'],
    'B': ['A', 'C', 'D'],
    'C': ['B', 'E'],
    'D': ['A', 'E', 'B'],
    'E': ['C', 'D']
}
Start = 'A' → Output: ['A', 'B', 'D', 'C', 'E']
```

------

### 📈 Complexity & Real-World Usage:

- **Time:** O(V + E)
- **Space:** O(V)
- **Uses:** Shortest path (unweighted), social networks, level-order traversal, maze solving.

------

### 🔢 Pseudocode:

```bash
function bfs(graph, start):
    queue = [start]
    visited = set(start)
    while queue not empty:
        node = queue.pop()
        visit(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                queue.append(neighbor)
                visited.add(neighbor)
```

------

### 🐍 Python Code:

```python
from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    result = []

    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            result.append(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
    return result

# Test
graph = {
    'A': ['B', 'D'],
    'B': ['A', 'C', 'D'],
    'C': ['B', 'E'],
    'D': ['A', 'E', 'B'],
    'E': ['C', 'D']
}

print(bfs(graph, 'A'))  # output: ['A', 'B', 'D', 'C', 'E']
```

------

### 📝 Interview Notes:

- Highlight use of `queue` and `visited set`.
- Often tested in matrix/grid problems (e.g., number of islands).

------

## **18. Depth First Search (DFS)**

### 📘 Simple Explanation + Example:

DFS explores as far as possible along each branch before backtracking.

**Example:**

```python
graph = {
    'A': ['B', 'D'],
    'B': ['A', 'C', 'D'],
    'C': ['B', 'E'],
    'D': ['A', 'E', 'B'],
    'E': ['C', 'D']
}
Start = 'A' → Output: ['A', 'B', 'C', 'E', 'D']
```

------

### 📈 Complexity & Real-World Usage:

- **Time Complexity:** O(V + E)
- **Space Complexity:** O(V) (due to recursion or stack)
- **Usage:** Topological sort, detecting cycles, solving puzzles like mazes.

------

### 🔢 Pseudocode:

```bash
function dfs(graph, node, visited):
    if node in visited:
        return
    mark node as visited
    for neighbor in graph[node]:
        dfs(graph, neighbor, visited)
```

------

### 🐍 Python Code:

```python

# DFS using recursion
def dfs_recursive(graph, node, visited=None, result=None):
    if visited is None:
        visited = set()
    if result is None:
        result = []

    if node in visited:
        return result

    visited.add(node)
    result.append(node)

    for neighbor in graph[node]:
        dfs_recursive(graph, neighbor, visited, result)

    return result

# DFS using stack
def dfs_iterative(graph, start):
    visited = set()
    stack = [start]
    result = []

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            result.append(node)
            # Add neighbors in reverse to maintain DFS order
            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(neighbor)

    return result

graph = {
    'A': ['B', 'D'],
    'B': ['A', 'C', 'D'],
    'C': ['B', 'E'],
    'D': ['A', 'E', 'B'],
    'E': ['C', 'D']
}

print(dfs_recursive(graph, 'A'))    # output: ['A', 'B', 'C', 'E', 'D']
print(dfs_iterative(graph, 'A'))    # output: ['A', 'B', 'C', 'E', 'D']
```

------

### 📝 Interview Notes:

- Emphasize the recursive nature.
- Mention using a stack for **iterative DFS**.
- Common follow-ups: detect cycle, connected components, topological sort.

------

## **19. Graph BFS Traversal**

#### 📘 Description:

Traverse all nodes in a graph level by level using Breadth-First Search.

**Example:**

```python
Input: Graph (adjacency list)
  {
    0: [1, 2],
    1: [0, 3],
    2: [0],
    3: [1]
  }
Start: 0
Output: [0, 1, 2, 3]
```

#### 📈 Complexity & Uses:

- **Time:** O(V + E), **Space:** O(V)
- Used in shortest path (unweighted), AI pathfinding, etc.

#### 🔢 Pseudocode:

```cpp
function bfs(graph, start):
    queue = [start]
    visited = set()
    while queue not empty:
        node = queue.pop(0)
        if node not in visited:
            visit node
            add neighbors to queue
```

#### 🐍 Python Code:

```python
from collections import deque

def bfs(graph, start):
    visited = set()
    queue = deque([start])
    result = []

    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            result.append(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
    return result

# Test
graph = {0: [1, 2], 1: [0, 3], 2: [0], 3: [1]}
print(bfs(graph, 0))  # Output: [0, 1, 2, 3]
```

#### 📝 Notes:

- Mention queue usage and visited set.
- Interviewers may ask for BFS in **matrix, tree**, or **maze problems**.

----

### **Topological Sort**

------

### 📌 **Simple Explanation + Example:**

**টপোলজিকাল সোর্ট** একটি **Directed Acyclic Graph (DAG)**-এর জন্য একটি অর্ডারিং পদ্ধতি, যেখানে প্রতিটি কাজ (node) তার পূর্ববর্তী কাজগুলোর পরে সম্পন্ন হয়।

📦 **Example:**
 ধরুন, আপনাকে নিচের টাস্কগুলো করতে হবে:

- A → B → C
- A → D
- B → E

এখানে `A` প্রথমে হবে, তারপর `B`, তারপর `C` এবং `E`। সম্ভব একটি টপোলজিকাল অর্ডার হতে পারে:
 **A → B → D → C → E**

------

### 📈 **কমপ্লেক্সিটি এবং ব্যবহার:**

- **Time Complexity:** O(V + E)
- **Space Complexity:** O(V)

---

## **20. Dijkstra’s Algorithm**

### 📘 Simple Explanation + Example:

Find the shortest path from a source node to all other nodes in a **weighted** graph with non-negative weights.

**Example:**

```python
Graph:
  0 → 1 (4)
  0 → 2 (1)
  2 → 1 (2)
  1 → 3 (1)
  2 → 3 (5)

Start: 0 → Output: {0: 0, 1: 3, 2: 1, 3: 4}
```

------

### 📈 Complexity & Real-World Usage:

- **Time:** O((V + E) log V) using priority queue
- **Space:** O(V)
- **Used in:** Google Maps, Network Routing, Robotics navigation

------

### 🔢 Pseudocode:

```bash
function dijkstra(graph, start):
    dist = distance of all nodes = inf
    dist[start] = 0
    priority_queue = [(0, start)]

    while priority_queue not empty:
        current_dist, node = pop from priority_queue
        for neighbor, weight in graph[node]:
            if current_dist + weight < dist[neighbor]:
                dist[neighbor] = current_dist + weight
                push (dist[neighbor], neighbor) to queue
    return dist
```

------

### 🐍 Python Code:

```python
import heapq

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    pq = [(0, start)]

    while pq:
        curr_dist, node = heapq.heappop(pq)

        for neighbor, weight in graph[node]:
            distance = curr_dist + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))

    return distances

# Test
graph = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: []
}
print(dijkstra(graph, 0))  # Output: {0: 0, 1: 3, 2: 1, 3: 4}
```

------

### 📝 Interview Notes:

- Must mention **min-heap** usage (`heapq` in Python).
- Graph must have **non-negative weights**.
- Common extensions: **track path**, use on **grid/maze**.

------

## **21. String Matching (Naive)**

### 📘 Simple Explanation + Example:

Search for a pattern in a text by checking all positions.

**Example:**

```python
Text: "hello"
Pattern: "ll" → Output: 2
```

------

### 📈 Complexity & Real-World Usage:

- **Time:** O(n * m) (n = text length, m = pattern length)
- **Space:** O(1)
- **Usage:** Text search, DNA sequence analysis, code plagiarism detection

------

### 🔢 Pseudocode:

```bash
function naive_search(text, pattern):
    for i in 0 to len(text) - len(pattern):
        if text[i:i+len(pattern)] == pattern:
            return i
    return -1
```

------

### 🐍 Python Code:

```python
def naive_search(text, pattern):
    n, m = len(text), len(pattern)
    for i in range(n - m + 1):
        if text[i:i + m] == pattern:
            return i
    return -1

# Test
print(naive_search("hello", "ll"))  # Output: 2
```

------

### 📝 Interview Notes:

- Brute-force version, can lead into **KMP**, **Rabin-Karp**, **Z-algorithm**.
- Works well for small inputs; explain limitation for large-scale search.

------
## **22. Recursive Reverse String**

### 📘 Simple Explanation + Example:

Use recursion to reverse the string.

**Example:**

```python
Input: "abc"
Output: "cba"
```

------

### 📈 Complexity & Real-World Usage:

- **Time:** O(n), **Space:** O(n) (due to recursion stack)
- **Used in:** Interviews to test recursion understanding.

------

### 🔢 Pseudocode:

```bash
function reverse_string(s):
    if len(s) <= 1:
        return s
    return reverse_string(s[1:]) + s[0]
```

------

### 🐍 Python Code:

```python
def reverse_string(s):
    if len(s) <= 1:
        return s
    return reverse_string(s[1:]) + s[0]

# Test
print(reverse_string("abc"))  # Output: "cba"
```

------

### 📝 Interview Notes:

- Emphasize **base case** and **recursive step**.
- You can be asked to convert to in-place or iterative version.

------

## **23. Pangram Check**

### 📘 Simple Explanation + Example:

Check if a sentence contains **every letter of the alphabet** at least once.

**Example:**

```python
Input: "The quick brown fox jumps over the lazy dog"
Output: True
```

------

### 📈 Complexity & Real-World Usage:

- **Time:** O(n)
- **Space:** O(1) (max 26 chars)
- **Used in:** Cryptography, language tests, NLP

------

### 🔢 Pseudocode:

```bash
function is_pangram(sentence):
    create set of all letters in sentence
    check if length of set >= 26
```

------

### 🐍 Python Code:

```python
import string

def is_pangram(sentence):

    set_all_sen_char = set(sentence.lower())
    set_all_ascii_char = set(string.ascii_lowercase)

    return set_all_ascii_char.issubset(set_all_sen_char)
    # return set(string.ascii_lowercase).issubset(set(sentence.lower()))

# Test
print(is_pangram("The quick brown fox jumps over the lazy dog"))  # Output: True
```

------

### 📝 Interview Notes:

- Handle **case-insensitivity**.
- Mention use of `set()` and `string.ascii_lowercase`.

------

## **24. Loss Function: Mean Squared Error (MSE)**

### 📘 Simple Explanation + Example:

MSE is the average of squared differences between predicted and actual values.

**Example:**

```python
y_true = [3, 5]
y_pred = [2, 5]
MSE = ((3-2)² + (5-5)²) / 2 = 0.5
```

------

### 📈 Complexity & Real-World Usage:

- **Time:** O(n)
- **Space:** O(1)
- **Used in:** Regression models, model evaluation

------

### 🔢 Pseudocode:

```bash
function mse(y_true, y_pred):
    error = 0
    for i in 0 to len(y_true):
        error += (y_true[i] - y_pred[i])^2
    return error / len(y_true)
```

------

### 🐍 Python Code:

```python
def mse(y_true, y_pred):
    return sum((a - b) ** 2 for a, b in zip(y_true, y_pred)) / len(y_true)

# Test
print(mse([3, 5], [2, 5]))  # Output: 0.5
```

------

### 📝 Interview Notes:

- Emphasize **penalizes large errors**.
- Often used with **gradient descent** in training ML models.

------

## 25. Anagram Check

#### 📘 Simple Explanation + Example:

Two words are anagrams if they contain the **same characters in any order**.

**Example:**
 `"listen"` and `"silent"` → True

#### 📈 Complexity & Usage:

- Time: O(n log n) if using sort; or O(n) using hash maps
- Space: O(n)
- **Used in:** spell-checkers, plagiarism detection, puzzles

#### 🧠 Pseudocode:

```python
if sorted(s1) == sorted(s2):
    return True
else:
    return False
```

#### 🐍 Python Code:

```python
def is_anagram(s1, s2):
    return sorted(s1) == sorted(s2)
```

(Alternative with `collections.Counter` for O(n) time)

```python
from collections import Counter
def is_anagram(s1, s2):
    return Counter(s1) == Counter(s2)
```

#### 💬 Interview Notes:

- Discuss trade-offs: sort vs hash map
- Unicode / case sensitivity may need handling in real apps

------

## **26. Greedy Algorithm: Activity Selection Problem**

------

#### 📘 **Simple Explanation + Example**:

**Goal**: Select the maximum number of non-overlapping activities that can be done by a single person.

Each activity has a `start` and `end` time. You must pick the maximum number of activities that **do not overlap**.

**Example**:
 Activities:
 `(start, end) = [(1, 3), (2, 4), (3, 5), (0, 6), (5, 7), (8, 9)]`

➡️ The optimal solution is:
 `[(1, 3), (3, 5), (5, 7), (8, 9)]` → 4 activities

------

#### ⏱️ **Complexity & Real-World Usage**:

- **Time Complexity**: `O(n log n)` (for sorting by end times)
- **Space Complexity**: `O(1)` (if sorting is done in-place)
- **Usage**:
  - Scheduling tasks/jobs
  - CPU process scheduling
  - Event organization and room assignment

------

#### 🧾 **Pseudocode**:

```bash
function selectActivities(activities):
    sort activities by end time
    selected = []
    last_end = -∞

    for activity in activities:
        if activity.start >= last_end:
            selected.append(activity)
            last_end = activity.end

    return selected
```

------

#### 🐍 **Python Code**:

```python
def activity_selection(activities):
    # Sort activities based on end time
    activities.sort(key=lambda x: x[1])
    
    selected = []
    last_end = 0

    for start, end in activities:
        if start >= last_end:
            selected.append((start, end))
            last_end = end
    
    return selected

# Example usage:
activities = [(1, 3), (2, 4), (3, 5), (0, 6), (5, 7), (8, 9)]
print("Selected Activities:", activity_selection(activities))
```

------

#### 📝 **Interview Notes**:

- Emphasize the **greedy choice property**: Always pick the activity that finishes earliest.
- Explain **why sorting by end time** is crucial — to leave room for as many future activities as possible.
- 🚫 Don’t confuse greedy with brute-force. Greedy makes a local optimum decision at each step.
- Mention trade-offs: Greedy does **not always work** for problems requiring **global optimization** (e.g., 0/1 knapsack).

------

## **27. Brute Force Search (General Case)**

------

#### 🧠 **Simple Explanation + Example**:

**Goal**: Search for a target value by **checking every possible candidate one-by-one**, without using any heuristics or shortcuts.

**Example**:
 Given a list of numbers: `[5, 2, 9, 4, 7]`, find if `4` exists.

We check:

- 5 ❌
- 2 ❌
- 9 ❌
- 4 → Found at index 3

It’s like **looking for a name in a stack of papers by checking each page**.

------

#### ⏱️ **Complexity & Real-World Usage**:

- **Time Complexity**: `O(n)`
- **Space Complexity**: `O(1)`
- Useful when:
  - The dataset is small.
  - No sorting or indexing is possible.
- ❌ Not scalable for large datasets.

------

#### 🧾 **Pseudocode**:

```bash
function brute_force_search(array, target):
    for i from 0 to length(array) - 1:
        if array[i] == target:
            return i
    return -1  // not found
```

------

#### 🐍 **Python Code**:

```python
def brute_force_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

# Example
arr = [5, 2, 9, 4, 7]
target = 4
result = brute_force_search(arr, target)
print("Target found at index:", result)
```

------

#### 📝 **Interview Notes**:

- Easy to implement and understand.
- ❌ Inefficient for large or sorted data — **mention Binary Search** (`O(log n)`) as a better alternative for sorted arrays.
- 🔍 Brute-force is a **first step** — but should be optimized later.
- Commonly used in:
  - Early-stage prototypes.
  - Exhaustive testing scenarios.
- 🧠 Sometimes referred to as **Linear Search**, but brute-force can apply to other domains (e.g., string matching, optimization).

------

## **28. Brute Force: Find All Pairs with Given Sum**

------

#### 📘 **Simple Explanation + Example**:

**Goal**: From an array, find all **pairs** of elements whose sum equals a target value `k`.

**Brute-force Approach**:
 Check **every possible pair** of elements in the array and see if their sum equals `k`.

**Example**:
 Array: `[1, 2, 3, 4, 5]`, Target sum: `6`
 Valid pairs: `(1, 5), (2, 4)`

------

#### ⏱️ **Complexity & Real-World Usage**:

- **Time Complexity**: `O(n^2)` — two nested loops
- **Space Complexity**: `O(1)` — no extra data structures used
- **Best Use Cases**:
  - Small input sizes
  - Baseline implementation to compare optimized algorithms
  - Verification of correctness in tests
  - Exhaustive search when no better strategy is available

------

#### 🧾 **Pseudocode**:

```bash
function findPairsBruteForce(arr, target):
    for i from 0 to n-1:
        for j from i+1 to n:
            if arr[i] + arr[j] == target:
                print arr[i], arr[j]
```

------

#### 🐍 **Python Code**:

```python
def find_pairs_brute_force(arr, target):
    n = len(arr)
    pairs = []

    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] + arr[j] == target:
                pairs.append((arr[i], arr[j]))
    
    return pairs

# Example usage
arr = [1, 2, 3, 4, 5]
target = 6
print("Pairs with sum", target, ":", find_pairs_brute_force(arr, target))
```

------

#### 📝 **Interview Notes**:

- Always mention this is the **most basic** or **naive approach**.
- ⚠️ Clearly explain **why it is inefficient** for large inputs (`O(n²)` growth).
- Show that brute-force ensures **completeness** — it won’t miss any solution.
- 🧠 Good starting point before discussing optimizations (e.g., hashing for `O(n)`).
- 🚫 Avoid brute-force in time-sensitive or large-scale applications unless no alternative.

------
