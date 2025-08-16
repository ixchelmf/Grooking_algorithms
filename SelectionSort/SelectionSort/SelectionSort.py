#Selection Sort

#first creat a function to find the smallest element in an array
def findSmallest(arr):
    smallest = arr[0]
    smallest_index = 0
    for i in range(1, len(arr)):
        if arr[i] < smallest:
            smallest = arr[i]
            smallest_index = i
    return smallest_index

#sorts an array
def selectionSort(arr):
    newArr = []
    #copy array before mutating
    copiedArr = list(arr) 
    for i in range(len(copiedArr)):
        #finds the samllest element in the array and adds it to the new array
        smallest = findSmallest(copiedArr)
        newArr.append(copiedArr.pop(smallest))
    return newArr

print(selectionSort([5,3,6,2,10]))
