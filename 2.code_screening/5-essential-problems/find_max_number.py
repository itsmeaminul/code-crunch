# input_array = [10, 12, 34, 45, 67, 89, 23, 56]
               
# print(max(input_array)) 

def find_max_number(arr):

    if not isinstance(arr, list) or not arr:
        return None
    
    max_num = arr[0]
    for num in arr:
        if num > max_num:
            max_num = num
    
    return max_num

# Test
input_array = [10, 12, 34, 45, 67, 89, 23, 56]
print(find_max_number(input_array))  # Output