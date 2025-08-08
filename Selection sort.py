print("Selection sort")
def insertion_sort(arr):
  for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j -= 1
    arr[j + 1] = key

arr = ["h", "a", "n", "d", "a", "l", "k", "a", "r", "i", "s", "a", "r", "b", "i"]
print("Data awal", end="\n")
print(arr)

insertion_sort(arr)
print("Hasil pengurutan: ", end="\n")
print(arr)