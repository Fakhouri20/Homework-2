import numpy as np

arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("Original Array:\n", arr)

print("1. Element at 3rd row, 1st column:", arr[2, 0])
print("2. Second column:", arr[:, 1])
print("3. Data type:", arr.dtype)

arr_copy = arr.copy()
arr_copy[0, 0] = 999
print("4. Copy modified:\n", arr_copy)
print("Original array:\n", arr)

arr_view = arr.view()
arr_view[0, 0] = 555
print("5. View modified:\n", arr_view)
print("Original array affected:\n", arr)

print("6. Shape:", arr.shape)

print("7. Elements with positions:")
for i in range(arr.shape[0]):
    for j in range(arr.shape[1]):
        print(f"Row {i}, Column {j} = {arr[i, j]}")

new_arr = np.ones((3, 3), dtype=int)

print("8. Vertical Join:\n", np.vstack((arr, new_arr)))
print("   Horizontal Join:\n", np.hstack((arr, new_arr)))

print("9. Split columns:")
for a in np.hsplit(arr, 3):
    print(a)

print("10. Position of 60:", np.where(arr == 60))
print("11. Sorted rows:\n", np.sort(arr, axis=1))
print("12. Elements > 50:", arr[arr > 50])

print("13. Random 2x3 array:\n", np.random.randint(1, 101, (2, 3)))

print("14. Square root:\n", np.sqrt(arr))
