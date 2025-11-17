def linearSearch(arr,x):
     print(len(arr),"length of array")
     for i in range(len(arr)-1):
          if(arr[i] == x):
               return i
     return -1


# Driver code
arr = [2,1,8,9,12,15,11,19]

x=15
# function calling
result = linearSearch(arr,x)
print(f"index of target value:{x} is:",result)


# Time complexity
# O(n)

# Space complexity
# O(1)

# Insert element 5 at index 2
print(arr,"before array insert")

arr.insert(2,5) # Time Complexity - O(n)
# because shifts happen after insertion

print(arr,"after array insert")

# remove an element from array
arr.remove(8) # Elements will shift again
# Time complexity: O(n)

print(arr,"after array delete")

arr.count(15) 

print(arr.count(15),"<- count" )

# Delete an element providing the index
arr.pop(4) #<- index which element want to delete

print(arr,"after poping 12")

# sorting the array
arr.sort()

print(arr,"after sorting")

# extract the index of any given element
print("Index: ",arr.index(11)," is the index of of 11") 

# To extent the original array
arr.extend([2,5,7,10])

print(arr,"after extending ")

# To reverse the array
arr.reverse()

print(arr,"After reverse")