# (arr=[5,3,1,7,9], target=1)

def linear_search(arr, target):

    for i, value in enumerate(arr):
        if value ==  target:
            return i
        
    return -1

# Test
print(linear_search(arr=[5,3,1,7,9], target=1))