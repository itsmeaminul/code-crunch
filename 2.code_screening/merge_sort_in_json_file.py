import os
import json

# [5, 3, 9, 7, 2]
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    merged= []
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

if __name__ == "__main__":
    # array = [5, 3, 9, 7, 2]
    # print(merge_sort(arr=array))

    INPUT_file_path = "input/array.json"
    OUTPUT_DIR = "output"
    OUTPUT_FILE_NAME = "ordered_class.json"
    saved_file_path = os.path.join(OUTPUT_DIR, OUTPUT_FILE_NAME)

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(INPUT_file_path, 'r', encoding='utf-8') as f:
        json_data = json.load(f)

    output_json = {}
    for class_name, numbers in json_data.items():
        sorted_numbers = merge_sort(numbers)
        output_json[class_name] = sorted_numbers

    # save output json
    with open(saved_file_path, 'w', encoding='utf-8') as f:
        json.dump(output_json, f)

    with open(saved_file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print(data)