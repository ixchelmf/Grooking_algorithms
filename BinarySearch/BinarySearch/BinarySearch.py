#Implementing Binary Search algorithm from Grooking Algorithms

def binary_search(arr,item):
    #low and high keep track of which part of the list you'll search in
    low = 0
    high =  len(arr)-1

    #while you havent't narrowed it down to one element ...
    while low <= high:
        #check the middle element
        mid = (low + high) // 2 #doble '/' performs a integer division, while only one / performs a floating point division
        guess =  arr[mid]

        #Found the item
        if guess == item:
            return mid
        #The guess was too high
        if guess > item:
            high = mid - 1
        #the guess was too low
        else:
            low = mid + 1
    #the item doesn't exists
    return None

my_list = [1,3,5,7,9]

print(binary_search(my_list, 3)) 
#-> 1 remember, lists start at 0, the second slot has index 1
print(binary_search(my_list, -1)) 
# -> none, mean null in python, it indicates that the item wasn't found