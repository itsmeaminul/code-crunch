def merge_sort(arr):
    if len(arr)<=1:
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
            i +=1
        else:
            merged.append(right[j])
            j +=1
    
    merged += left[i:]
    merged += right[j:]

    return merged

# def merge(left, right):
#     merged = []
#     while left and right:
#         merged.append(left.pop(0) if left[0] < right[0] else right.pop(0))
#     merged.extend(left or right)
#     return merged

# if __name__ == "__main__":
if __name__ == "__main__":
    array = [5,7,2,6,3]
    print(merge_sort(arr=array))