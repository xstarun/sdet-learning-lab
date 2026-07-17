input = [1,2,3,2,4]

def list_duplicate_checker(input):
    numbers_in_list = []

    for i in input:
        if  i in numbers_in_list :
           return "duplicates_found"
        else:
            return "unique records"
        


output = list_duplicate_checker(return)
        
list_duplicate_checker(input)
print (input,output)        