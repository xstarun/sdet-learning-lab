
def even_counter(nums):
    counter = 0
    for i in nums:
        if i%2 == 0 :
            counter = counter+1

    return counter  
#result = even_counter(nums)






nums = [1, 2, 3, 4, 5, 6]
even_counter(nums)
print(even_counter(nums))
#print(result) 


def odd_counter(nums_odd):
    counter = 0
    for i in nums_odd:
        if i%2 == 1 :
            counter = counter+1

    return counter  
#result = even_counter(nums)






nums_odd = [1, 2, 3, 4, 5, 6]
#even_counter(nums)
print(odd_counter(nums_odd))
#print(result) 