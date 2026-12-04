###
# Prints some array elements
#
arr = [2, 3, 7, 5, 4]

print(arr)
print('Number of elements', len(arr))
print('First value', arr[0])
print('Second value', arr[1])
print('Last value', arr[-1])
print('Second to last value', arr[-2])
print('middle value', arr[len(arr) // 2])
print('all values', end=' ')
for i in arr:
    print(i, end=' ')   

